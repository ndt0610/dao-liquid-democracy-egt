# Evolutionary Dynamics of Voter Apathy and Collusion in Liquid Democracy DAO Governance

This Python project connects a smooth three-strategy replicator model to a 1000-round liquid-democracy network simulation. The equations, delegation rules, and phase addenda are in [`MATH_SPEC.md`](MATH_SPEC.md). Phase 4 analyzes saved CSV data and renders seven 300 DPI figures. Phase 5's local web and observed-voting-power design is in [`PHASE5_DESIGN.md`](PHASE5_DESIGN.md); its app and empirical data are not yet implemented. No real Snapshot voting-power sample has been supplied or fabricated.

## Reproduce on Windows with Python 3.12

Run from the repository root. The seven pinned direct dependencies were installed from wheels and checked in a clean Python 3.12 environment on Windows. Streamlit is prepared for Phase 5; EGTTools and Seaborn were removed because the repository does not call them.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check

# Phase 1: analytical equilibria and basin estimates
.\.venv\Scripts\python.exe scripts\run_experiments.py

# Phase 2: optional machine-specific performance benchmark
.\.venv\Scripts\python.exe scripts\benchmark_phase2.py

# Phase 3: 150 paired-seed runs × 1000 rounds; about 3.5 minutes on the tested laptop
.\.venv\Scripts\python.exe scripts\run_phase3.py

# Phase 4: CSV-only analysis, then all seven figures
.\.venv\Scripts\python.exe scripts\analyze_phase4.py
.\.venv\Scripts\python.exe scripts\plot_results.py --phase1
.\.venv\Scripts\python.exe -m pytest -q
```

To regenerate **only Phase-4 tables and fig03–fig07** from the CSV files already present, run the final two scripts without `--phase1`:

```powershell
.\.venv\Scripts\python.exe scripts\analyze_phase4.py
.\.venv\Scripts\python.exe scripts\plot_results.py
```

These two commands do not rerun the network simulation. The `--phase1` option regenerates fig01–fig02 by integrating the analytical ODE. The 1000-round experiment schedule and four-worker setting are in `configs/phase3_experiments.json`; all three scenario files contain their full parameter sets. `scripts/run_phase3.py --smoke` runs a small process-pool check under the workspace `work/` directory.

## Outputs

| Location | Contents |
| --- | --- |
| `results/raw/analytical_equilibria*.csv`, `analytical_basin_estimates.csv` | Phase-1 equilibrium and finite-grid sensitivity results |
| `results/raw/phase2_benchmark.csv` | One-thread delegation-plus-metrics timings |
| `results/raw/phase3_<experiment>_<regime>_<scenario>.csv` | Nine round-level network trajectories, 150,000 rows total |
| `results/raw/phase3_seed_summary.csv` | All-round and tail-round statistics for each of 150 runs |
| `results/raw/phase3_aggregate_summary.csv` | Nine group summaries across paired seeds |
| `results/raw/phase3_run_meta.json` | Runtime, configurations, worker count, versions, code commit |
| `results/tables/table01_main_summary.{csv,md}` | Mean ± SD and median [Q25–Q75] for all requested metrics |
| `results/tables/table02_paired_tests.{csv,md}` | Two-sided paired Wilcoxon tests and Holm-adjusted p-values |
| `results/tables/table03_early_mechanism.{csv,md}` | First-50, round-0, and first-capture diagnostics |
| `results/figures/fig01...fig07...png` | Seven 300 DPI report figures |

The Wilcoxon correction is applied separately to each five-metric family within an experiment, initial regime, and scenario comparison. The tests omit paired NaNs and return p=1 when all differences are zero. Seed-level variation is the unit of analysis; 200 rounds from one seed are not treated as 200 independent replicates.

## Interpretation limits

- `is_lase` is Jacobian-based local stability. `is_ess` is a finite directional probe and is not a universal mathematical proof.
- The Phase-1 basin fractions use 55 interior starts, a horizon of 120, and `x_C > 0.9` as the endpoint cutoff.
- In `quadratic`, using `sqrt(token_weight)` changes both direct voting weight and the attractiveness of a delegate under the agreed rule.
- The Phase-4 early diagnostics are observational. The round-level CSVs do not identify each failed cap/depth attempt or record `D`-to-`A` versus `D`-to-`C` routing. Consequently they cannot by themselves prove a particular routing mechanism caused capture.
- `gini_active` can be zero when only one delegate is active. Read it alongside `gini_all` and `active_delegate_count`.
- The interior saddle's `x_C` coordinate is an equilibrium coordinate, not a universal capture threshold.
