# Evolutionary Dynamics of Voter Apathy and Collusion in Liquid Democracy DAO Governance

This Python project connects a smooth three-strategy replicator model to a 1000-round liquid-democracy network simulation. The equations, delegation rules, and phase addenda are in [`MATH_SPEC.md`](MATH_SPEC.md). Phase 4 analyzes saved CSV data and renders seven 300 DPI figures. Phase 5 adds a four-tab local Streamlit dashboard and a separate Snapshot-voter-VP-informed sensitivity experiment, following [`PHASE5_DESIGN.md`](PHASE5_DESIGN.md).

The scientific synthesis and claim/evidence/limitation matrix are in the Vietnamese [REPORT.md](REPORT.md). Phase 6 adds paired mechanism ablations and a four-level inequality sensitivity study; it does not alter `app.py`.

## Reproduce on Windows with Python 3.12

Run from the repository root. The eight pinned direct dependencies were installed from wheels and checked in a clean Python 3.12 environment on Windows. Streamlit and Plotly serve the local interactive app; Matplotlib remains for report figures.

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

# Phase 5: refresh the selected public proposal, run 10 paired empirical-VP seeds
.\.venv\Scripts\python.exe scripts\fetch_snapshot_data.py
.\.venv\Scripts\python.exe scripts\run_snapshot_calibration.py

# Phase 6: 6A mechanism ablation and 6B inequality sensitivity
.\.venv\Scripts\python.exe scripts\run_phase6.py
.\.venv\Scripts\python.exe -m pytest -q
```

## Phase 5: observed voter VP and local web app

The checked-in sample is a **complete set of 832 votes** from the closed, public [Arbitrum Foundation proposal](https://snapshot.box/#/s:arbitrumfoundation.eth/proposal/0x83774601c51c3d35a5247d19dcef0651cde49aafa72e5eaf6f3f263411441e17) “AIP: Approve Release of Frozen ETH and ARB” (closed 2026-11-16). The Hub returned pages of 500 and 332 votes, all with positive finite VP and unique voter addresses. The source, checksum, field definition and descriptive tail fit are recorded in `data/snapshot_meta.json`; the observed values are in `data/snapshot_sample.csv`.

To refresh the same proposal or use another suitable closed proposal, then rerun the 10 paired seeds × 3 rules:

```powershell
.\.venv\Scripts\python.exe scripts\fetch_snapshot_data.py
.\.venv\Scripts\python.exe scripts\run_snapshot_calibration.py
```

The fetch script checks complete pagination, duplicate voters and sample integrity. A new proposal can be supplied with `--proposal-id`; it must have 600–2,500 public votes and at least 500 positive unique voters. Network or API failure raises an error and does not create a substitute sample. The experiment uses `healthy_start`, N=500, T=1000, seeds 0–9 and all three scenario configurations. It takes each seed's empirical VP sample **without replacement**, normalizes the total to one, and shares it across scenarios. Phase-3 CSVs are never overwritten.

Open the local dashboard:

```powershell
.\.venv\Scripts\streamlit.exe run app.py --server.address 127.0.0.1
```

Open the displayed `http://127.0.0.1:8501` URL. The four lazily rendered tabs are **ODE và tam giác**, **Mạng ủy quyền**, **Mô phỏng sống**, and **Kết quả nghiên cứu**. The ODE tab immediately shows an interactive Plotly simplex, equilibrium diagnostics, three presets, and a user-chosen initial A/C share (D is the remainder). The graph tab shows one simulated round at N=45, hoverable wallet details, point selection, and a route inspector. The live tab runs paired scenarios at N=100–500 and T=100–1000, with three zoomable trajectory charts and a scrubber that reads any saved round without rerunning the simulation. The research tab separates the 150-run synthetic study from the 30-run Snapshot-voter-VP sensitivity study, includes an interactive paired-seed chart, and retains Tables 01–04 and the seven report PNG downloads. Automatic Vietnamese findings are derived from the current calculation or saved tables and state their scientific limits. See [`results/tables/PHASE5_2_HANDOFF.md`](results/tables/PHASE5_2_HANDOFF.md) for the interaction and verification notes.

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
| `data/snapshot_sample.csv`, `snapshot_meta.json` | Complete observed voter VP for one proposal, validation metadata and tail fit |
| `results/raw/phase5_snapshot_*` | 30 separate empirical-VP sensitivity runs and run metadata |
| `results/tables/table04_snapshot_sensitivity.{csv,md}` | Paired Wilcoxon tests and matched-seed descriptive comparison |
| `results/tables/table05_mechanism_ablation.{csv,md}` | Static, early and tail routing ablations with paired tests |
| `results/tables/table06_decoupling_boundary.{csv,md}` | Four-level token-inequality sensitivity and paired tests |
| `results/figures/fig08...fig09...png` | Phase-6 routing and inequality figures, 300 DPI |
| `results/raw/phase6_seed_windows.csv`, `phase6_run_meta.json` | Paired seed summaries and run provenance |
| `results/raw/phase6_6A_*.csv.gz` | Per-round Phase-6 mechanism trajectories with routing telemetry |

The Wilcoxon correction is applied separately to each five-metric family within an experiment, initial regime, and scenario comparison. The tests omit paired NaNs and return p=1 when all differences are zero. Seed-level variation is the unit of analysis; 200 rounds from one seed are not treated as 200 independent replicates.

## Interpretation limits

- `is_lase` is Jacobian-based local stability. `is_ess` is a finite directional probe and is not a universal mathematical proof.
- The Phase-1 basin fractions use 55 interior starts, a horizon of 120, and `x_C > 0.9` as the endpoint cutoff.
- In `quadratic`, using `sqrt(token_weight)` changes both direct voting weight and the attractiveness of a delegate under the agreed rule.
- The Phase-4 early diagnostics are observational. The round-level CSVs do not identify each failed cap/depth attempt or record `D`-to-`A` versus `D`-to-`C` routing. Consequently they cannot by themselves prove a particular routing mechanism caused capture.
- `gini_active` can be zero when only one delegate is active. Read it alongside `gini_all` and `active_delegate_count`.
- The interior saddle's `x_C` coordinate is an equilibrium coordinate, not a universal capture threshold.
- Snapshot `vote.vp` is recorded voting power of **wallets that voted on one proposal** under that proposal's strategy. It is not a census of all eligible wallets or guaranteed raw token balances. The sampled trust graph, A/D/C labels, payoffs, and strategy evolution remain synthetic.
- The fitted Pareto tail index uses the top 20% of observed positive VP (167 values), a continuous-Pareto MLE, a KS diagnostic and 200 seeded bootstrap replicates. It describes this sample and is **not** inserted into the simulations. In the observed sample, the largest ten VP values sum to 80.8% of total observed VP.
- In the 10-seed healthy-start sensitivity run, Baseline and Quadratic both have mean tail capture 1.000; Quadratic improves concentration metrics but does not prevent capture in this setup. The 10 seeds and one proposal do not support a general claim about real DAO outcomes.
