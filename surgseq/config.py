"""Parameters reported in the paper (Section 4)."""

# Operating rooms and institutional session (Monday to Friday, 08:00-17:00)
ROOMS = 10
SESSION_START_H = 8
SESSION_END_H = 17
EXTENDED_SESSION_END_H = 20          # extended session tested in E3
WORKDAYS = 5
HORIZON_DAYS = 7                     # emergencies arrive on every day of the week

# Dispatching
RULES = ("FIFO", "SPT", "LPT")       # FIFO = the hospital's historical order (status quo)
INFORMATION = ("expected", "perfect_foresight")
#   expected          : order by the mean duration of the case's ICD-10 code (known before surgery)
#   perfect_foresight : order by the realised duration (an upper bound, not an implementable rule)
ASSIGNMENT = ("Sequential", "Alternating")
#   Sequential  : a free room keeps taking consecutive cases until the next one does not fit
#   Alternating : one case per free room at each decision epoch
AGEING_CAP_WEEKS = 4                 # cases waiting >= 4 weeks move to the front of the list
FLOOR_MIN = 15.0                     # minimum surgical duration (minutes)

# Turnover between patients: empirical intervals between consecutive cases in the same room and day
TURNOVER_RANGE_MIN = (5.0, 90.0)
TURNOVER_N = 13_836
TURNOVER_MEAN_MIN = 36.0
TURNOVER_MEDIAN_MIN = 24.0

# Emergency arrivals: Bayesian non-homogeneous Poisson process by weekday x hour, fitted with exposure
EMERGENCY_RATES_FILE = "data/emergency_rates.csv"

# Experiments
E1_COHORT = dict(cases=500, period=("2020-01-02", "2020-01-24"), replications=30,
                 seeds=[1000 + 37 * r for r in range(30)])
E2_WEEKS = 209                       # consecutive real weeks, one week per window
E3_CARRY_OVER = dict(rooms=10, reserved_rooms=0, session_end_h=(17, 20))
E4_BENCHMARK = dict(rooms=10, sizes=(40, 60, 90), instances_per_size=20,
                    information=("expected", "perfect_foresight"), test="paired Wilcoxon signed-rank")
