"""Apply the ordering rules, the ageing cap and the case selection to a synthetic list,
and draw one week of emergency arrivals.

Usage: python examples/inspect_rules.py examples/synthetic_week_n130.json
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from surgseq import apply_ageing_cap, draw_arrivals, expected_count, load_rates, order, select_case  # noqa: E402

inst = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "examples/synthetic_week_n130.json"))
est = np.array(inst["expected_min"])
n = inst["n"]
print(f"Synthetic elective list: {n} cases, {inst['rooms']} rooms, session {inst['session'][0]}:00-{inst['session'][1]}:00")

for rule in ("FIFO", "SPT", "LPT"):
    o = order(rule, est, inst["listing_order"])
    print(f"  {rule:4s} first five cases: {o[:5]}  expected minutes: {np.round(est[o[:5]]).astype(int).tolist()}")

spt = order("SPT", est)
capped = apply_ageing_cap(spt, inst["weeks_waiting"], cap_weeks=4)
n_old = sum(w >= 4 for w in inst["weeks_waiting"])
print(f"Ageing cap (4 weeks): {n_old} cases move ahead of the SPT order; first five: {capped[:5]}")

# A room frees at 15:30 (930 min) with the session ending at 17:00 (1020 min)
queue = order("LPT", est)
for bf in (False, True):
    pos = select_case(queue, est, start=930, limit=1020, backfill=bf)
    what = "no case: head-of-line blocking" if pos is None else f"case {queue[pos]} ({est[queue[pos]]:.0f} min)"
    print(f"Room free at 15:30, LPT queue, backfilling={bf}: {what}")

rates = load_rates()
arr = draw_arrivals(rates, days=7, rng=5)
print(f"Emergency arrivals in one simulated week: {len(arr)} "
      f"(expected {expected_count(rates, weekdays=range(7)):.2f} per week)")
