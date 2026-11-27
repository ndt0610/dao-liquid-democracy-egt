# Project rules

- Follow `MATH_SPEC.md` for model assumptions and parameter values. Raise a concrete discrepancy before changing an equation or interpreting an unstated boundary case.
- Implement phases in order. Phase 1 contains the analytical ODE, equilibrium analysis, tests, tables, and simplex figures. Do not add network simulation behavior until its phase begins.
- Use Python 3.12. Keep numerical functions deterministic and side effect free; use explicit seeds when stochastic phases are added.
- Store numerical outputs under `results/raw/` and figures under `results/figures/`. Preserve the configuration and seed with each network experiment.
- Use state order `(A, D, C)` throughout. Check simplex conservation and nonnegative shares in tests.
- Report Jacobian based local stability (`is_lase`) separately from the sampled ESS inequality (`is_ess`). A sampled ESS result is numerical evidence, not a mathematical proof.
- Keep network generation separate from the inner simulation loop; use NumPy arrays for repeated per-voter operations.
- Phase 2 contains trust-graph generation, one-round delegation resolution, concentration metrics, and benchmarking only. Payoff and Fermi updates begin in Phase 3 after their network rules are specified.
- Phase 3 follows the v1.2 addendum. Pair graph, raw token weights, and initial strategy labels across scenarios for each seed; log round t before updating strategies. Keep the three scenario configurations explicit in `configs/`.
- Save complete network trajectories as CSV and maintain seed-level and aggregate summaries. Record run duration, worker count, library versions, and Git commit in run metadata.
- Phase 4 reads existing CSV data only. Use paired seed-level statistics, disclose Holm correction families and missing-value handling, and present early mechanism diagnostics as observational unless routing-level evidence exists.
- Phase 5 follows `docs/history/PHASE5_DESIGN.md`. Label Snapshot `vote.vp` as observed voting power among voters of one proposal, not raw balances of every wallet. Preserve the 150-run baseline and keep empirical sensitivity outputs separate. The web app must call core modules rather than duplicate their logic.
