"""Décisions causales, puis exécution différée. Tous les prix sont au comptant."""

import math
import random
from collections import deque
from dataclasses import dataclass
from datetime import timedelta
from statistics import median

HISTORY = 90 * 24
N_RATES = HISTORY // 8
RULES = ("B0", "B1", "H01", "H02", "H03", "H04")


@dataclass(frozen=True)
class Settings:
    capital: float = 1000.0
    size: float = 100.0
    fee_bps: float = 5.0
    slippage_bps: float = 2.0
    lag: int = 1
    seed: int = 41

    def __post_init__(self):
        if not (0 < self.size <= self.capital < math.inf):
            raise ValueError("taille et capital incompatibles")
        if not (0 <= self.fee_bps < 10000 and 0 <= self.slippage_bps < 10000):
            raise ValueError("frais ou glissement hors limites")
        if self.size * (1 + self.fee_bps / 10000) > self.capital:
            raise ValueError("capital insuffisant avec les frais")
        if not isinstance(self.lag, int) or self.lag < 1:
            raise ValueError("délai entier positif requis")


def funding_high(rates, now):
    if len(rates) != N_RATES + 1:
        return None
    if not timedelta(0) <= now - rates[-1][0] < timedelta(hours=8):
        return None
    if any(b[0] - a[0] != timedelta(hours=8)
           for a, b in zip(rates, list(rates)[1:])):
        return None
    values = sorted(x[1] for x in list(rates)[:-1])
    return rates[-1][1] > values[math.ceil(0.90 * N_RATES) - 1]


def decisions(rows, lag):
    """Les filtres n'ont accès qu'au présent et aux valeurs passées."""
    history = deque(maxlen=N_RATES + 1)
    next_index = HISTORY
    for i, current in enumerate(rows):
        if current.funding_at is not None:
            if current.funding_at != current.time or current.funding_rate is None:
                raise ValueError("publication de financement incohérente")
            history.append((current.time, current.funding_rate))
        if i < next_index or current.mid > rows[i - 1].mid * 0.98:
            continue
        next_index = i + lag + 4
        high = funding_high(history, current.time)
        tight = current.spread <= median(x.spread for x in rows[i-24:i])
        before, now = rows[i-1].open_interest, current.open_interest
        falling = None if before is None or now is None else now <= before * 0.95
        yield i, {"B0": True, "B1": False, "H01": high, "H02": tight,
                  "H03": falling, "H04": None if high is None else high and tight}


def replay(rows, events, cfg, rule):
    cash = peak = cfg.capital
    drawdown = fees = gross = 0.0
    log = []
    fee, slip = cfg.fee_bps / 10000, cfg.slippage_bps / 10000
    missing = 0
    for i, signals in events:
        start, stop = i + cfg.lag, i + cfg.lag + 4
        buy, sell = rows[start], rows[stop]
        record = {"rule": rule, "signal": rows[i].time.isoformat(),
                  "entry": buy.time.isoformat(), "exit": sell.time.isoformat(),
                  "status": "filtré", "buy": None, "sell": None, "net": None}
        log.append(record)
        if signals[rule] is None:
            record["status"] = "donnée absente"
            missing += 1
            continue
        if not signals[rule]:
            continue
        entry = buy.ask * (1 + slip)
        qty = cfg.size / entry
        if qty > buy.ask_size or cash < cfg.size * (1 + fee):
            record["status"] = "entrée refusée"
            continue
        # Interdire la disparition silencieuse d'une position invendable.
        if qty > sell.bid_size:
            raise ValueError(f"{rule} : profondeur de sortie insuffisante à {sell.time}")
        exit_price = sell.bid * (1 - slip)
        proceeds = qty * exit_price
        costs = fee * (cfg.size + proceeds)
        net = proceeds - cfg.size - costs
        for q in rows[start:stop+1]:
            equity = cash - cfg.size * (1 + fee) + qty * q.bid * (1 - slip) * (1 - fee)
            peak = max(peak, equity)
            drawdown = max(drawdown, 1 - equity / peak)
        cash += net
        fees += costs
        gross += proceeds - cfg.size
        record.update(status="exécuté", buy=entry, sell=exit_price, net=net)
    profits = [x["net"] for x in log if x["net"] is not None]
    status = "bloqué" if missing else ("descriptif" if profits or rule == "B1" else "sans opération")
    stats = dict(rule=rule, status=status, trades=len(profits), missing=missing,
                 refused=sum(x["status"] == "entrée refusée" for x in log),
                 gross=gross, fees=fees, net=cash-cfg.capital,
                 return_pct=100*(cash/cfg.capital-1), drawdown_pct=100*drawdown,
                 without_best=sum(profits)-max([0.0]+profits))
    if missing:
        # Les opérations observables restent dans le journal, jamais de total partiel classé.
        for key in ("gross", "fees", "net", "return_pct", "drawdown_pct", "without_best"):
            stats[key] = None
    return stats, log


def simulate(rows, cfg):
    if len(rows) < HISTORY + cfg.lag + 5:
        raise ValueError("historique insuffisant pour 90 jours et une sortie à quatre heures")
    all_events = list(decisions(rows, cfg.lag))
    events = [e for e in all_events if e[0] + cfg.lag + 4 < len(rows)]
    summary, journal = [], []
    for rule in RULES:
        stats, log = replay(rows, events, cfg, rule)
        summary.append(stats)
        journal.extend(log)
    base = summary[0]
    outcomes = [x["net"] for x in journal if x["rule"] == "B0" and x["net"] is not None]
    for s in summary:
        s["delta_B0"] = None if s["net"] is None else s["net"] - base["net"]
        s["random_median"] = None
        # Référence descriptive, à fréquence égale, sans réinvestissement.
        if s["net"] is not None and 0 < s["trades"] <= len(outcomes) and not base["refused"]:
            rng = random.Random(cfg.seed)
            s["random_median"] = median(sum(rng.sample(outcomes, s["trades"])) for _ in range(501))
    return {"events": len(events), "incomplete": len(all_events)-len(events),
            "summary": summary, "journal": journal}
