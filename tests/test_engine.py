import io
import unittest
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from capricorne.__main__ import campaign
from capricorne.data import HOUR, UTC, Quote, export_quotes, read_quotes, stamp, synthetic
from capricorne.engine import HISTORY, Settings, decisions, simulate


def controlled():
    """Un choc connu après le préchauffage, puis une hausse à la sortie."""
    rows = []
    for i in range(HISTORY + 6):
        t = datetime(2024, 1, 1, tzinfo=UTC) + i * HOUR
        publication = i % 8 == 0
        rate = 0.002 if i == HISTORY else 0.0001
        mid = 105 if i < HISTORY else 100
        if i == HISTORY + 5:
            mid = 110
        rows.append(Quote(t, mid, mid, 2, 2, t if publication else None,
                          rate if publication else None, 90 if i == HISTORY else 100))
    return rows


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.rows = controlled()

    def test_known_signal_and_two_sided_fees(self):
        r = simulate(self.rows, Settings(fee_bps=10, slippage_bps=0))
        self.assertEqual(r["events"], 1)
        for s in r["summary"]:
            if s["rule"] == "B1":
                self.assertEqual(s["net"], 0)
                continue
            self.assertEqual(s["trades"], 1)
            self.assertAlmostEqual(s["gross"], 10)
            self.assertAlmostEqual(s["fees"], 0.21)
            self.assertAlmostEqual(s["net"], 9.79)
            self.assertEqual(s["without_best"], 0)
        self.assertEqual(r["journal"][0]["entry"], self.rows[-5].time.isoformat())

    def test_future_rate_rejected(self):
        self.rows[-6] = replace(self.rows[-6], funding_at=self.rows[-5].time)
        with self.assertRaisesRegex(ValueError, "publication"):
            simulate(self.rows, Settings())

    def test_future_prices_cannot_change_past_signal(self):
        before = list(decisions(self.rows, 1))
        self.rows[-1] = replace(self.rows[-1], bid=123, ask=124)
        self.assertEqual(list(decisions(self.rows, 1)), before)

    def test_skipped_shock_still_reserves_four_hours(self):
        self.rows[-6] = replace(self.rows[-6], funding_rate=0)
        self.rows[-5] = replace(self.rows[-5], bid=90, ask=90)
        ev = list(decisions(self.rows, 1))
        self.assertEqual(len(ev), 1)
        self.assertFalse(ev[0][1]["H01"])

    def test_incomplete_event_is_separate(self):
        self.rows[-1] = replace(self.rows[-1], bid=96, ask=96)
        self.assertEqual(simulate(self.rows, Settings())["incomplete"], 1)

    def test_missing_oi_blocks_only_h03(self):
        self.rows[-6] = replace(self.rows[-6], open_interest=None)
        stats = simulate(self.rows, Settings())["summary"]
        self.assertEqual([s["rule"] for s in stats if s["net"] is None], ["H03"])

    def test_missing_rate_blocks_funding_filters(self):
        self.rows[8] = replace(self.rows[8], funding_at=None, funding_rate=None)
        stats = simulate(self.rows, Settings())["summary"]
        self.assertEqual([s["rule"] for s in stats if s["net"] is None], ["H01", "H04"])

    def test_no_phantom_exit(self):
        self.rows[-1] = replace(self.rows[-1], bid_size=0.1)
        with self.assertRaisesRegex(ValueError, "sortie"):
            simulate(self.rows, Settings())

    def test_no_phantom_entry(self):
        self.rows[-5] = replace(self.rows[-5], ask_size=0.1)
        s = simulate(self.rows, Settings())["summary"][0]
        self.assertEqual((s["trades"], s["refused"]), (0, 1))

    def test_no_trade(self):
        result = simulate([replace(q, bid=100, ask=100) for q in self.rows], Settings())
        self.assertEqual(result["events"], 0)
        self.assertEqual(result["summary"][0]["status"], "sans opération")

    def test_higher_costs_reduce_net(self):
        a = simulate(self.rows, Settings(fee_bps=1))
        b = simulate(self.rows, Settings(fee_bps=20))
        self.assertLess(b["summary"][0]["net"], a["summary"][0]["net"])

    def test_parameters(self):
        for bad in (dict(fee_bps=-1), dict(lag=0), dict(size=1e6), dict(capital=float("nan"))):
            with self.assertRaises(ValueError):
                Settings(**bad)

    def test_csv_and_end_boundary(self):
        buf = io.StringIO()
        export_quotes(self.rows, buf)
        buf.seek(0)
        self.assertEqual(read_quotes(buf, self.rows[-2].time), self.rows[:-1])
        with self.assertRaises(ValueError):
            stamp("2025-01-01T10:00:00")

    def test_invalid_input(self):
        for data in ([self.rows[0], self.rows[2]], self.rows[:1]*2,
                     [replace(self.rows[0], bid=1000)], [replace(self.rows[0], ask=float("nan"))],
                     [replace(self.rows[0], funding_at=self.rows[1].time)]):
            buf = io.StringIO()
            export_quotes(data, buf)
            buf.seek(0)
            with self.assertRaises(ValueError):
                read_quotes(buf, data[-1].time)

    def test_restart_and_protect_results(self):
        with TemporaryDirectory() as tmp:
            args = (self.rows, Settings(), "CSV", Path(tmp))
            path = campaign(*args)
            self.assertEqual(campaign(*args), path)
            self.assertEqual(len(list(Path(tmp).iterdir())), 1)
            (path / "journal.csv").write_text("à préserver", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "conservé"):
                campaign(*args)

    def test_costs_apply_to_bid_ask_and_slippage(self):
        self.rows[-5] = replace(self.rows[-5], bid=98, ask=101)
        self.rows[-1] = replace(self.rows[-1], bid=103, ask=105)
        s = simulate(self.rows, Settings(fee_bps=0, slippage_bps=10))["summary"][0]
        self.assertAlmostEqual(s["net"], 100 * (103 * 0.999 / (101 * 1.001) - 1))

    def test_lag_and_cooldown(self):
        rows = list(self.rows)
        for i in range(5):
            last = rows[-1]
            rows.append(replace(last, time=last.time+HOUR, bid=95, ask=95))
        r = simulate(rows, Settings(lag=2))
        self.assertEqual(r["events"], 1)
        self.assertEqual(r["journal"][0]["exit"], rows[HISTORY+6].time.isoformat())

    def test_csv_holdout_does_not_change_results(self):
        rows = synthetic()
        end = rows[-1000].time
        buf = io.StringIO()
        export_quotes(rows, buf)
        buf.seek(0)
        prefix = read_quotes(buf, end)
        self.assertEqual(simulate(prefix, Settings()), simulate(rows[:-999], Settings()))

    def test_seed_and_all_rules(self):
        rows = synthetic()
        self.assertEqual(rows, synthetic())
        res = simulate(rows, Settings())
        self.assertEqual(len(res["journal"]), 6*res["events"])
        self.assertTrue(all(s["trades"] for s in res["summary"] if s["rule"] != "B1"))


if __name__ == "__main__":
    unittest.main()
