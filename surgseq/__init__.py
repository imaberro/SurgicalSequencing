"""Surgical case sequencing: public showcase.

Included: the ordering rules and case selection (rules.py), the emergency arrival process
(arrivals.py) and the parameters (config.py). The simulation engine, the duration model
and the optimisation benchmark are exposed as documented interfaces only.
"""
from . import config
from .arrivals import draw_arrivals, expected_count, load_rates
from .rules import apply_ageing_cap, order, select_case

__all__ = ["order", "apply_ageing_cap", "select_case", "load_rates", "draw_arrivals",
           "expected_count", "config"]
