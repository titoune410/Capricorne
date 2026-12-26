"""Lancer avec python3 -m capricorne demo ou python3 -m capricorne csv --help."""

import argparse
import csv
import hashlib
import io
import json
import tempfile
from dataclasses import asdict
from pathlib import Path

from . import __version__
from .data import export_quotes, read_quotes, stamp, synthetic
from .engine import Settings, simulate
from .report import render


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"


def journal_csv(rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=["rule", "signal", "entry", "exit", "status",
                                           "buy", "sell", "net"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def campaign(quotes, settings, source, output):
    result = simulate(quotes, settings)
    buf = io.StringIO()
    export_quotes(quotes, buf)
    snapshot = buf.getvalue()
    meta = dict(version=__version__, settings=asdict(settings), source=source,
                data_sha256=hashlib.sha256(snapshot.encode()).hexdigest(),
                rows=len(quotes), start=quotes[0].time.isoformat(), end=quotes[-1].time.isoformat())
    meta["id"] = hashlib.sha256(encode(meta).encode()).hexdigest()[:20]
    target = output / meta["id"]
    journal = result.pop("journal")
    files = {"rapport.html": render(result, meta),
             "journal.csv": journal_csv(journal),
             "resultats.json": encode({"meta": meta, **result})}
    if source == "Données synthétiques":
        files["exemple.csv"] = snapshot
    if target.exists():
        if all((target / name).is_file() and (target / name).read_bytes() == body.encode()
               for name, body in files.items()):
            return target
        raise ValueError(f"résultat existant différent, conservé dans {target}")
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as temp:
        bundle = Path(temp) / "complete"
        bundle.mkdir()
        for name, body in files.items():
            (bundle / name).write_bytes(body.encode())
        bundle.rename(target)
    return target


def main():
    parser = argparse.ArgumentParser(description="Capricorne • simulation au comptant")
    modes = parser.add_subparsers(dest="mode", required=True)
    for name in ("demo", "csv"):
        cmd = modes.add_parser(name)
        cmd.add_argument("--output", type=Path, default=Path("runs"))
        cmd.add_argument("--capital", type=float, default=1000.0)
        cmd.add_argument("--size", type=float, default=100.0)
        cmd.add_argument("--fee-bps", type=float, default=5.0)
        cmd.add_argument("--slippage-bps", type=float, default=2.0)
        cmd.add_argument("--lag", type=int, default=1)
        cmd.add_argument("--seed", type=int, default=41)
        if name == "csv":
            cmd.add_argument("input", type=Path)
            cmd.add_argument("--end", required=True, help="Dernière heure de développement UTC, incluse")
    args = parser.parse_args()
    try:
        cfg = Settings(args.capital, args.size, args.fee_bps, args.slippage_bps, args.lag, args.seed)
        if args.mode == "demo":
            rows = synthetic(cfg.seed)
            label = "Données synthétiques"
        else:
            with args.input.open(encoding="utf-8-sig", newline="") as src:
                rows = read_quotes(src, stamp(args.end))
            label = "CSV fourni • développement"
        path = campaign(rows, cfg, label, args.output)
    except (OSError, ValueError, csv.Error, OverflowError) as err:
        parser.error(str(err))
    print(f"{label} • simulation uniquement\nRapport : {(path / 'rapport.html').resolve()}")


if __name__ == "__main__":
    main()
