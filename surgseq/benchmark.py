"""Benchmark against optimisation (E4, paper Section 5.4). Interface only.

Ten rooms, one session, n = 40, 60 and 90 cases, 20 instances per size. Two information
regimes: plans built with expected durations and executed with realised ones, and plans
built with perfect foresight (an upper bound). Every plan is executed with the same rule:
a room starts a case only if its estimated duration fits in the remaining session time,
otherwise it skips to the next case; a started case is never interrupted.
"""
from ._reserved import reserved


def dispatch(order, estimate, realised, rooms=10, capacity_min=540):
    """Online dispatching: the room that frees first takes the first case in the queue
    whose estimate fits. Returns cases served, sum of completion times and overtime."""
    return reserved()


def ga_plan(estimate, rooms=10, capacity_min=540, seed=0):
    """Genetic algorithm (adapted to one stage) returning a room and an order per case."""
    return reserved()


def exact_plan(estimate, rooms=10, capacity_min=540):
    """CP-SAT model maximising the cases that fit (multiple knapsack), SPT order per room."""
    return reserved()


def execute_plan(plan, estimate, realised, capacity_min=540):
    """Execute a fixed plan with realised durations under the common execution rule."""
    return reserved()
