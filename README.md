# SurgicalSequencing

**From Job Shops to Operating Rooms: A Throughput-Oriented Scheduling Framework for Surgical Case Sequencing**

Andrés Leiva-Araos, Pablo Aguilera, Bady Gana, José J. Caro-Miranda, Marcelo Becerra-Rozas

*Manuscript under review.*

---

The study asks how much more elective surgery a public hospital can complete within its institutional session (Monday to Friday, 08:00–17:00, ten shared operating rooms) by changing only the order in which cases are taken. A discrete-event simulation, built from the records of a Chilean public hospital, compares ordering rules borrowed from job-shop scheduling:

- **FIFO**: the hospital's historical order (the status quo);
- **SPT / LPT**: shortest or longest case first, ordered by the **expected** duration of each case (the mean of its ICD-10 code, known before surgery), or by the realised duration as a **perfect-foresight** bound;

together with **backfilling** (a free room takes the next case that fits instead of idling), a first-case overrun, Sequential or Alternating room assignment, rooms reserved for emergencies and an **ageing cap** that moves cases waiting four weeks or more to the front. Emergencies arrive from a Bayesian non-homogeneous Poisson process by weekday and hour, and every case is followed by an empirical turnover.

Four experiments: **E1** a controlled cohort of 500 cases (30 replications); **E2** 209 consecutive real weeks; **E3** a chronological waiting list with carry-over; **E4** a benchmark against a genetic algorithm and an exact CP-SAT model.

![Two days of ten rooms under three rules](figures/gantt_rules.png)

## Results at a glance

Share of the weekly elective load completed within institutional hours, 104 real weeks (2022–2023), ten rooms (E2):

| Configuration | Within hours |
|---|---:|
| Hospital (observed) | 79.7% |
| FIFO, simulated | 84.8% |
| SPT (expected durations) | 92.9% |
| FIFO + backfilling | 93.9% |
| SPT (expected durations) + backfilling | **96.7%** |

Cases served in one session of ten rooms, mean of 20 instances (E4). All methods plan with expected durations and are executed with realised ones, except the perfect-foresight bound:

| Cases | SPT dispatching | GA plan | Exact plan | FIFO | Exact, perfect foresight |
|---:|---:|---:|---:|---:|---:|
| 40 | **32.65** | 31.22 | 31.70 | 31.75 | 36.55 |
| 60 | **37.30** | 35.46 | 36.75 | 34.75 | 44.55 |
| 90 | **43.30** | 40.18 | 43.10 | 35.15 | 52.70 |

SPT dispatching serves significantly more cases than the GA plan at every size (paired Wilcoxon test, p < 0.001) and at least as many as the exact plan, at the cost of some overtime. In the waiting list (E3), SPT halves the mean wait but lets the longest cases wait much longer; the ageing cap and backfilling bound that tail. Full results in [`results/`](results/).

![Benchmark](figures/benchmark.png)

## What this repository contains

This is a **public showcase** of the study. It includes:

| Path | Content |
|---|---|
| `surgseq/rules.py` | The ordering rules (FIFO, SPT, LPT), the ageing cap and the case selection with and without backfilling (head-of-line blocking) |
| `surgseq/arrivals.py` | The emergency arrival process (non-homogeneous Poisson by weekday and hour) |
| `surgseq/config.py` | The parameters reported in the paper |
| `surgseq/simulator.py`, `durations.py`, `benchmark.py` | Documented interfaces of the simulation engine, the duration model and the optimisation benchmark |
| `data/emergency_rates.csv` | Hourly emergency arrival rates by weekday (posterior means; aggregated, no patient-level data) |
| `examples/` | A synthetic elective-list generator and a script that applies the rules |
| `results/` | Aggregated results of the four experiments |
| `figures/` | Figures of the paper |

| Results file | Experiment |
|---|---|
| `e1_controlled_cohort.csv` | E1: controlled cohort, 30 replications, means and 95% confidence half-widths |
| `e2_real_weeks.csv` | E2: hospital vs simulated configurations, by period |
| `e3_waiting_list.csv` | E3: waiting time in weeks (all, long, oncological and fracture cases), sessions to 17:00 and 20:00 |
| `e4_benchmark.csv`, `e4_paired_tests.csv` | E4: cases served, gap to the bound, overtime, and paired tests against SPT |

The simulation engine, the fitted duration model, the genetic algorithm, the CP-SAT model and the experiment pipeline are **not** included. The full implementation is available from the corresponding author on reasonable request.

The hospital data are not included either: they are anonymised clinical-operational records provided under an institutional data-use authorisation. The example list is synthetic, with random durations.

## Quick look

```bash
pip install -r requirements.txt
python examples/make_synthetic_week.py --n 130
python examples/inspect_rules.py examples/synthetic_week_n130.json
```

```
Synthetic elective list: 130 cases, 10 rooms, session 8:00-17:00
  SPT  first five cases: [12, 108, 69, 123, 126]  expected minutes: [22, 23, 24, 38, 38]
Ageing cap (4 weeks): 12 cases move ahead of the SPT order; ...
Room free at 15:30, LPT queue, backfilling=False: no case: head-of-line blocking
Room free at 15:30, LPT queue, backfilling=True: case 52 (90 min)
Emergency arrivals in one simulated week: 6 (expected 6.82 per week)
```

## Citation

If you refer to this work, please cite the paper (reference to be updated upon publication):

```bibtex
@unpublished{leiva2026jobshops,
  author = {Leiva-Araos, Andr{\'e}s and Aguilera, Pablo and Gana, Bady and
            Caro-Miranda, Jos{\'e} J. and Becerra-Rozas, Marcelo},
  title  = {From Job Shops to Operating Rooms: A Throughput-Oriented Scheduling
            Framework for Surgical Case Sequencing},
  note   = {Manuscript under review},
  year   = {2026}
}
```

## License

Copyright © 2026 the authors. All rights reserved. See [NOTICE](NOTICE).
