"""Discrete-event simulation of the operating rooms (paper Section 4). Interface only.

A central dispatcher scans the free rooms; emergencies take priority, surgeries are never
interrupted, and elective cases are taken in the order of the chosen rule
(surgseq.rules.order) with the selection logic of surgseq.rules.select_case. Elective
cases start Monday to Friday within the institutional session and must end by its close,
except, optionally, the first case of the day in each room. Every case is followed by an
empirical turnover. Common random numbers are used across rules: the same seed gives the
same realised durations, turnovers and emergency arrivals.
"""
from dataclasses import dataclass

from ._reserved import reserved


@dataclass
class Config:
    rule: str = "SPT"                 # FIFO | SPT | LPT
    information: str = "expected"     # expected | perfect_foresight
    assignment: str = "Sequential"    # Sequential | Alternating
    rooms: int = 10
    reserved_rooms: int = 0           # e: rooms kept for emergencies only
    session_end_h: int = 17
    backfill: bool = False
    first_case_overrun: bool = True
    emergency_multiplier: float = 1.0


def simulate(electives, duration_model, rates, turnover, cfg: Config, seed: int) -> dict:
    """Simulate one horizon (E1: controlled cohort, 30 replications).

    Returns elective and emergency cases completed, the share of the elective load
    completed within institutional hours, utilisation over the session, elective
    completion time and emergency waiting (mean and 90th percentile).
    """
    return reserved()


def simulate_week(durations, priority_order, turnovers, er_arrivals, er_durations, er_turnovers,
                  cfg: Config) -> dict:
    """Replay one real week of the hospital (E2) or one week of the carry-over list (E3)."""
    return reserved()


def simulate_waiting_list(weeks, cfg: Config, ageing_cap_weeks=None) -> dict:
    """Chronological waiting list with carry-over (E3): cases not served in a week stay
    on the list; returns waiting time in weeks (mean, 90th percentile, maximum) overall
    and for long, oncological and fracture cases."""
    return reserved()
