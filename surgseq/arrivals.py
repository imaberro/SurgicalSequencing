"""Emergency arrivals: non-homogeneous Poisson process by weekday and hour (paper Section 4.2).

The rates in data/emergency_rates.csv are the posterior means of a Bayesian NHPP fitted
with exposure (number of observed days of each weekday). They are aggregated hourly
rates; no patient-level record is included.
"""
import csv
from pathlib import Path

import numpy as np

DAY = 1440
WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def load_rates(path=Path(__file__).resolve().parent.parent / "data" / "emergency_rates.csv") -> dict:
    """Return {weekday (0 = Monday): array of 24 hourly rates (arrivals per hour)}."""
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return {d: np.array([float(r[name]) for r in rows]) for d, name in enumerate(WEEKDAYS)}


def draw_arrivals(rates: dict, days: int = 7, start_weekday: int = 0, multiplier: float = 1.0,
                  rng=None) -> np.ndarray:
    """Arrival times in minutes from the start of the horizon (piecewise-constant NHPP)."""
    rng = np.random.default_rng(rng)
    out = []
    for d in range(days):
        lam = rates[(start_weekday + d) % 7] * multiplier
        width = DAY // len(lam)
        for b, r in enumerate(lam):
            k = rng.poisson(max(r, 0.0) * width / 60.0)
            if k:
                out.extend(d * DAY + b * width + rng.random(k) * width)
    return np.sort(np.floor(np.asarray(out))).astype(int)


def expected_count(rates: dict, weekdays=range(5), hours=range(24)) -> float:
    """Expected number of arrivals over the given weekdays and hours."""
    return float(sum(rates[d][h] for d in weekdays for h in hours))
