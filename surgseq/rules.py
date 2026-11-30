"""Ordering rules and case selection (paper Sections 3 and 4).

These functions decide WHICH elective case a free operating room takes next. They are
the decision logic studied in the paper; the discrete-event engine that calls them
(surgseq.simulator) is exposed as an interface only.
"""
from typing import Optional, Sequence

import numpy as np


def order(rule: str, estimate: Sequence[float], listing: Optional[Sequence[float]] = None) -> list:
    """Return the indices of the elective list in the order a rule serves them.

    Args:
        rule: 'FIFO' (listing order, the hospital's status quo), 'SPT' (shortest first)
            or 'LPT' (longest first).
        estimate: duration used to order the cases. With expected durations this is the
            mean of the case's ICD-10 code; with perfect foresight it is the realised duration.
        listing: key of the listing order used by FIFO (e.g. the scheduled start time
            recorded by the hospital). Defaults to the input order.
    """
    est = np.asarray(estimate, dtype=float)
    if rule == "FIFO":
        key = np.arange(len(est)) if listing is None else np.asarray(listing)
        return list(np.argsort(key, kind="stable"))
    if rule == "SPT":
        return list(np.argsort(est, kind="stable"))
    if rule == "LPT":
        return list(np.argsort(-est, kind="stable"))
    raise ValueError(f"unknown rule {rule!r}")


def apply_ageing_cap(base_order: Sequence[int], age_weeks: Sequence[float], cap_weeks: int = 4) -> list:
    """Move cases that have waited at least `cap_weeks` to the front (oldest first),
    keeping the rule's order for the rest (E3, ageing cap)."""
    age = np.asarray(age_weeks)
    old = [i for i in np.argsort(-age, kind="stable") if age[i] >= cap_weeks]
    olds = set(old)
    return old + [i for i in base_order if i not in olds]


def select_case(queue: Sequence[int], duration: Sequence[float], start: float, limit: float,
                backfill: bool, first_case_overrun: bool = False) -> Optional[int]:
    """Position in `queue` of the case a free room starts at time `start`, or None.

    Without backfilling only the head of the queue is considered: if it does not finish by
    `limit` the room takes no further elective case that day (head-of-line blocking, P4).
    With backfilling the room takes the first case in the queue that fits.
    With `first_case_overrun`, the first case of the day in a room may end after `limit`.
    """
    for pos, j in enumerate(queue):
        if first_case_overrun or start + duration[j] <= limit:
            return pos
        if not backfill:
            return None
    return None
