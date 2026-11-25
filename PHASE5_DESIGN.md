# Phase 5 design decision — observed voting power and interactive demo

Status: implemented. Existing Phases 1–4 remain the scientific baseline. This phase adds a local interactive presentation and one explicitly limited empirical sensitivity experiment. The selected closed proposal has 832 complete votes and the 30 paired runs use `healthy_start`.

## Scientific boundary

Snapshot Hub `vote.vp` is the voting power recorded for an address **that voted on a particular proposal**, under that space's strategy at that proposal's snapshot. It is neither an inventory of all eligible wallets nor necessarily a raw token balance; a strategy may account for delegation or other rules. A single proposal supplies no observed social trust graph, A/D/C labels, payoff parameters, or longitudinal behavior. Therefore the Phase-5 experiment must be labelled **Snapshot-voter-VP-informed sensitivity**, never “validation of real DAO dynamics” or full model calibration.

The empirical comparison substitutes only the initial voting-weight vector. The BA trust graph, initial strategies, delegation rule, payoff and Fermi dynamics remain synthetic. Maintain paired graph, strategy labels and random seeds across Baseline, Cap + Depth and Quadratic. The published 150-run Phase-3 data must not be overwritten.

## Decisions on the four external projects

| Project | Decision |
| --- | --- |
| Socrats/EGTTools | Remove the unused direct dependency. Its matrix-based simplex helper is unsuitable as a cross-check of this state-dependent nonlinear payoff field. Continue with SciPy plus our tested simplex plotter. Do not claim EGTTools was used. |
| dedis-students/student_25_liquid_democracy | Cite as related work / visualization inspiration only. Keep the existing CSR resolver. Draw one-round delegation from our own `DelegationResult.delegate`; do not copy implementation. |
| StefanKit/DAO_contributors | Cite as related empirical research, not as the source of our sample. Query Snapshot Hub directly and record the exact proposal. |
| Blockchain-Decentralisation-Index/consensus-decentralization | Cite for context on decentralization measures. The existing `metrics.py` remains the source of calculations and tests; no external runtime dependency. |

Seaborn is also unused and is removed from the direct dependencies. The required runtime is Python 3.12 with pinned NumPy, SciPy, NetworkX, pandas, Matplotlib, Streamlit, and pytest for tests. GraphQL uses `urllib.request`; Plotly and a second web framework are unnecessary for this local demo.

## Data acquisition and estimation

1. `scripts/fetch_snapshot_data.py` uses a verified **closed, public, unencrypted** proposal with at least 500 distinct voters having finite `vp > 0` and 600–2,500 votes so full pagination is practical. Prefer a documented ERC-20 voting-power strategy, but still label the field `vp`, not “token balance”. The selected Arbitrum proposal's vote query was verified before it became the default; a much larger proposal returned HTTP 504 during design.
2. Retrieve **every vote of the selected proposal** with `first`/`skip` pages; record page counts and reject a partial dataset. Retry bounded transient HTTP 429/502/503/504 failures with timeout and backoff; abort with a clear error after the limit. Check GraphQL `errors`, stable proposal ID, unique voter, finite positive `vp`, and closed state. If repeat votes exist, preserve the latest vote by timestamp and document the rule.
3. Write `data/snapshot_sample.csv` with `voter`, `vp`, `vote_id`, `created`; write `data/snapshot_meta.json` with source URL, space, proposal ID/title, close time, retrieval time, strategies, total and positive/unique vote counts, page completeness, field definition, filters, and a SHA-256 checksum. Do not fabricate a fallback “real” sample when the API fails.
4. Fit a **descriptive upper-tail index** to positive `vp` values: set `xmin` at the empirical 80th percentile, require at least 50 tail observations, use the continuous-Pareto MLE `alpha_hat = n_tail / sum(log(vp/xmin))`, and report `xmin`, `n_tail`, a KS fit diagnostic and a seeded bootstrap 95% interval. If fit assumptions fail, report “not estimable”; empirical resampling remains available. This alpha does not automatically replace the Phase-3 Pareto assumption.
5. `scripts/run_snapshot_calibration.py` runs N=500, T=1000, `healthy_start` (0.70, 0.20, 0.10), 10 paired seeds × 3 scenarios using a **single empirical positive-VP sample without replacement per seed**, normalized to sum one and shared across scenarios. The graph/strategies/seeds stay paired. Save seed-level, aggregate, metadata and trajectories separately as `phase5_snapshot_*`. Report paired uncertainty and descriptive comparison to Phase 3; do not attribute differences solely to the weight distribution without stating the sampling design.

## Local web app

Entry point: `app.py`, `streamlit run app.py`. Four navigation sections, rendered lazily; expensive computations run only after a button/form submission. `app.py` is a thin adapter around existing `src/dao_egt` functions. Keep numerical logic and data validation in ordinary Python modules so CLI and UI use identical rules. Matplotlib renders plots; NetworkX is used only to lay out the small inspection graph.

1. **ODE / simplex:** controls for `c_v`, `alpha`, `R`, `l_d`, `gamma`, plus an optional starting share; use `ModelParams`, `find_equilibria_and_stability`, `integrate_trajectory`, and `plot_simplex`. Show whatever number of equilibria the chosen parameters produce, residual, Jacobian-based LASE, and finite-probe ESS with its limitation. Never promise exactly six equilibria.
2. **One-round delegation graph:** N=25–80, scenario and seed. Show A/D/C nodes, log-scaled voting weight, trust edges muted, selected directed `delegate` edges, depth, and `root == -1` as unresolved/stuck. Show `V_A`, `V_C`, stuck share, Nakamoto, `gini_all`. Label cycles or cap/depth rejection **only if new reason codes are instrumented and tested**; `root == -1` alone does not identify the cause. Use a deterministic layout and a selected-node/path inspector to avoid an unreadable 80-node hairball.
3. **Live simulation:** N=100–500, T=100–1000, regime, seed, and Pareto or available empirical VP source. One click runs all three scenarios from a paired initial state, with bounded progress updates and no duplicate simulation implementation. Show strategies, concentration, capture/quorum, and source/provenance. Cache completed runs by all inputs. Disable empirical mode with a clear message until the sample passes validation.
4. **Research results:** read-only filters and downloads for the three Phase-4 tables and seven PNGs, plus a separate Phase-5 comparison card/table if data exists. Never relabel Phase-3 synthetic runs as empirical.

Use `st.tabs(..., on_change="rerun")` with `.open` (supported by the checked Streamlit 1.56.0 installation) or conditional navigation so hidden sections do not recompute. `st.form` and `st.session_state` retain inputs/results. Streamlit's `AppTest` covers boot, empty empirical state, each section, and a small live run; tests of the pure modules cover pagination, invalid/duplicate VP, fitting, paired seeds, and conservation. Run a visual browser pass at N=80 and N=500.

## Delivery gates and commands

1. **Data gate:** complete, reproducible Snapshot sample with metadata; otherwise stop the empirical experiment and report the API failure. Synthetic web mode can still operate.
2. **Computation gate:** paired 30-run experiment, no change to Phase-3 artifacts, full pytest pass.
3. **UI gate:** all four sections operate locally, no slow computation on mere page open, AppTest and visual pass, README commands and limits updated.

Create the isolated Windows environment and verify wheels before implementing the app:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
```

## Primary references

- [Snapshot Hub GraphQL examples](https://github.com/snapshot-labs/snapshot-docs/blob/master/tools/api/README.md)
- [Snapshot voting-power semantics](https://github.com/snapshot-labs/snapshot-docs/blob/master/user-guides/voting/vote.md)
- [Streamlit tabs and lazy execution](https://docs.streamlit.io/develop/api-reference/layout/st.tabs)
- [Streamlit AppTest](https://docs.streamlit.io/develop/concepts/app-testing)
- [EGTTools simplex helper API](https://egttools.readthedocs.io/en/master/_autosummary/egttools.plotting.simplified.plot_replicator_dynamics_in_simplex.html)
