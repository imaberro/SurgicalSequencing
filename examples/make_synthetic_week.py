"""Generate a synthetic elective list in the input format of the simulator.

The durations are drawn at random; they are NOT clinical data. The real instances are
built from anonymised hospital records that cannot be shared (see the Data Availability
statement of the paper).

Usage: python examples/make_synthetic_week.py [--n 130] [--seed 0]
"""
import argparse
import json

import numpy as np


def synthetic_week(n: int, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    expected = rng.lognormal(np.log(90), 0.6, n).clip(15, 600)            # minutes, known before surgery
    realised = (expected * rng.lognormal(-0.045, 0.3, n)).clip(15, 720)    # minutes, known after surgery
    return {"description": "synthetic elective list (random durations, not clinical data)",
            "n": n, "rooms": 10, "session": [8, 17],
            "listing_order": list(range(n)),
            "expected_min": np.round(expected, 1).tolist(),
            "realised_min": np.round(realised, 1).tolist(),
            "weeks_waiting": (rng.geometric(0.45, n) - 1).tolist(),
            "turnover_min": np.round(rng.uniform(5, 90, n), 1).tolist()}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=130)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    with open(f"examples/synthetic_week_n{args.n}.json", "w") as f:
        json.dump(synthetic_week(args.n, args.seed), f, indent=1)
