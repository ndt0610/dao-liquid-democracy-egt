# Evolutionary Dynamics of Voter Apathy and Collusion in Liquid Democracy DAO Governance

Phases 1–3 implement the smooth, well-mixed replicator model, network delegation, concentration metrics, and the 1000-round evolving-strategy simulation defined in [`MATH_SPEC.md`](MATH_SPEC.md). DAO data calibration and publication figures belong to Phase 4.

## Run on Windows with Python 3.12

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts\run_experiments.py
.\.venv\Scripts\python.exe scripts\plot_results.py
.\.venv\Scripts\python.exe scripts\benchmark_phase2.py
.\.venv\Scripts\python.exe scripts\run_phase3.py
```

The first script writes default equilibria, one-factor sensitivity equilibria, and finite-grid basin estimates to `results/raw/`. The second integrates the analytical ODE to draw 300 DPI phase portraits in `results/figures/`. The columns `is_lase` and `is_ess` are separate. `is_ess` records the finite directional test specified in `MATH_SPEC.md`, so it is not a formal ESS proof. The basin estimate uses 55 interior starts, time horizon 120, and an endpoint cutoff of `x_C > 0.9`.

The latest clean Windows Python 3.12 installation was verified with wheel-only packages and `pip check` before the Phase 1 run.

The Phase-2 benchmark resolves 1000 independent rounds per scenario and network size using fixed strategy labels. It measures delegation plus concentration metrics only; estimates for 20 seeds do not include Phase-3 payoff or Fermi update work. Its inputs are in `configs/phase2_benchmark.json`, and measurements are in `results/raw/phase2_benchmark.csv`.

The Phase-3 runner uses `configs/phase3_experiments.json` and the three scenario files. It runs paired seeds in four worker processes, writes one trajectory CSV per experiment/regime/scenario, plus seed and aggregate summaries and `phase3_run_meta.json` under `results/raw/`. Use `scripts/run_phase3.py --smoke` for a small worker-pool check; smoke output goes under `work/` outside this repository.

## Interpretation notes for Phase 3

- `cap_depth` can freeze votes that cannot find a valid representative. Its effect on quorum must be reported alongside its effect on concentration.
- In `quadratic`, candidate attraction uses `sqrt(token_weight)` as specified, so both direct voting weight and delegation choices can change.
- The interior saddle's `x_C` coordinate is a local equilibrium coordinate, not a universal capture threshold for every starting state.
