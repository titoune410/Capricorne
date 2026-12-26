"""Snapshots horaires. Les champs sont définis par leur date de disponibilité."""

import csv
import math
import random
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

UTC = timezone.utc
HOUR = timedelta(hours=1)
HEADER = ("timestamp", "bid", "ask", "bid_size", "ask_size",
          "funding_at", "funding_rate", "open_interest")


@dataclass(frozen=True)
class Quote:
    time: datetime
    bid: float
    ask: float
    bid_size: float
    ask_size: float
    funding_at: datetime | None = None
    funding_rate: float | None = None
    open_interest: float | None = None

    @property
    def mid(self):
        return (self.bid + self.ask) / 2

    @property
    def spread(self):
        return (self.ask - self.bid) / self.mid


def stamp(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None or dt.utcoffset() != timedelta(0):
        raise ValueError("horodatage UTC explicite requis")
    if dt.minute or dt.second or dt.microsecond:
        raise ValueError("heure UTC ronde requise")
    return dt


def number(raw, positive=False):
    x = float(raw)
    if not math.isfinite(x) or (positive and x <= 0):
        raise ValueError("valeur non finie ou non positive")
    return x


def read_quotes(stream, end):
    """Ne pas entrer dans la période postérieure à la borne de développement."""
    reader = csv.reader(stream, strict=True)
    if tuple(next(reader, [])) != HEADER:
        raise ValueError("en-tête incorrect, voir data/README.md")
    result = []
    for i, row in enumerate(reader, 2):
        try:
            if len(row) != len(HEADER):
                raise ValueError("colonnes manquantes ou surnuméraires")
            ts, b, a, bs, ask_qty, fa, fr, oi = row
            when = stamp(ts)
            if when > end:
                break
            if result and when != result[-1].time + HOUR:
                raise ValueError("trou, doublon ou heures hors ordre")
            bid, ask = number(b, True), number(a, True)
            if ask < bid:
                raise ValueError("carnet croisé")
            if bool(fa) != bool(fr):
                raise ValueError("publication de financement incomplète")
            # Les publications sont ponctuelles, jamais propagées aux heures suivantes.
            if fa and stamp(fa) != when:
                raise ValueError("financement futur ou date de publication incorrecte")
            result.append(Quote(when, bid, ask, number(bs, True), number(ask_qty, True),
                                when if fa else None, number(fr) if fr else None,
                                number(oi, True) if oi else None))
        except ValueError as exc:
            raise ValueError(f"ligne {i} : {exc}") from exc
    if not result or result[-1].time != end:
        raise ValueError("la borne de développement doit figurer dans le CSV")
    return result


def export_quotes(quotes, stream):
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(HEADER)
    for q in quotes:
        writer.writerow((q.time.isoformat(), q.bid, q.ask, q.bid_size, q.ask_size,
                         q.funding_at.isoformat() if q.funding_at else "",
                         q.funding_rate, q.open_interest))


def synthetic(seed=41):
    """Scénario artificiel avec chocs réguliers, sans calibration de marché."""
    rng = random.Random(seed)
    start = datetime(2024, 1, 1, tzinfo=UTC)
    rows = []
    price = 40000.0
    for i in range(24 * 365):
        t = start + i * HOUR
        shock = i % 53 == 13
        price *= math.exp(rng.gauss(0, 0.0035) - 0.026 * shock)
        half = rng.uniform(0.00004, 0.0004)
        rate = round(rng.gauss(0.0001, 0.00025), 8) if i % 8 == 0 else None
        oi = 100000 * (1 + rng.uniform(-0.02, 0.02))
        if shock and rng.random() < 0.45:
            oi *= 0.90
        rows.append(Quote(t, round(price * (1 - half), 3),
                          round(price * (1 + half), 3), 1.0, 1.0,
                          t if rate is not None else None, rate, int(oi)))
    return rows
