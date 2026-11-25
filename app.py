"""DAO Governance Lab — local interactive research dashboard."""

from __future__ import annotations

import json
import sys
from dataclasses import replace
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.delegation_graph import A, C, run_delegation_round  # noqa: E402
from dao_egt.math_model import ModelParams, find_equilibria_and_stability  # noqa: E402
from dao_egt.metrics import voting_metrics  # noqa: E402
from dao_egt.plotting import plot_simplex  # noqa: E402
from dao_egt.simulation import (INITIAL_REGIMES, SimulationParams, paired_initial_state,
                                simulate_run)  # noqa: E402
from dao_egt.snapshot_data import verify_saved_sample  # noqa: E402
from dao_egt.snapshot_sensitivity import paired_observed_state  # noqa: E402
from dao_egt.web_views import delegation_figure, delegation_path, trajectory_figure  # noqa: E402

SCENARIOS = ("baseline", "cap_depth", "quadratic")
SCENARIO_NAMES = {"baseline": "Baseline", "cap_depth": "Cap + Depth", "quadratic": "Quadratic"}
FIGURES = {
    "01 · ODE simplex": "fig01_simplex_default.png",
    "02 · ODE sensitivity": "fig02_simplex_sweep_alpha.png",
    "03 · Basin sensitivity": "fig03_ode_sensitivity_basin.png",
    "04 · Network trajectories": "fig04_network_trajectories_main.png",
    "05 · Paired seeds": "fig05_bimodality_paired_seeds.png",
    "06 · Early indicators": "fig06_concentration_and_early_mechanism.png",
    "07 · Scale robustness": "fig07_scale_robustness.png",
}
TABLES = {
    "01 · Full summary": "table01_main_summary.csv",
    "02 · Paired tests": "table02_paired_tests.csv",
    "03 · Early diagnostics": "table03_early_mechanism.csv",
    "04 · Snapshot VP sensitivity": "table04_snapshot_sensitivity.csv",
}


def style() -> None:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Fira+Sans:wght@400;500;600;700&display=swap');
    html, body, [data-testid="stApp"] { font-family: 'Fira Sans', system-ui, sans-serif; }
    h1, h2, h3 { letter-spacing: -0.025em; color: #0F172A; }
    [data-testid="stApp"] { background: #F8FAFC; }
    .block-container { max-width: 1330px; padding-top: 1.4rem; padding-bottom: 3rem; }
    .lab-hero { background: linear-gradient(120deg,#0F172A 0%,#172D4D 70%,#1F4775 100%);
      color:#FFFFFF; border-radius:18px; padding:30px 34px; margin-bottom:22px; }
    .lab-eyebrow { color:#93C5FD; font: 600 12px 'Fira Code', monospace; letter-spacing:.16em;
      text-transform:uppercase; margin-bottom:12px; }
    .lab-hero h1 { color:#FFFFFF; font-size:2.25rem; line-height:1.12; margin:0 0 12px; }
    .lab-hero p { color:#E2E8F0; max-width:740px; font-size:1.05rem; line-height:1.55; margin:0; }
    .lab-kicker { font:600 12px 'Fira Code', monospace; letter-spacing:.12em; color:#475569;
      text-transform:uppercase; margin:20px 0 4px; }
    .lab-note { border-left:4px solid #3B82F6; background:#EFF6FF; padding:14px 18px;
      border-radius:0 10px 10px 0; color:#1E3A5F; line-height:1.5; margin:12px 0 20px; }
    .lab-source { color:#334155; font-size:.94rem; line-height:1.5; }
    code { font-family:'Fira Code', ui-monospace, monospace; }
    button { cursor:pointer; transition: background-color 180ms ease, border-color 180ms ease; }
    button:focus-visible, a:focus-visible { outline:3px solid #F97316 !important; outline-offset:2px; }
    @media (max-width:640px) { .block-container { padding: .8rem 1rem 2rem; }
      .lab-hero { padding:22px 20px; } .lab-hero h1 { font-size:1.65rem; } }
    @media (prefers-reduced-motion:reduce) { button { transition:none; } }
    </style>
    """, unsafe_allow_html=True)


def header() -> None:
    st.markdown("""<div class="lab-hero"><div class="lab-eyebrow">DAO GOVERNANCE / RESEARCH LAB</div>
    <h1>Explore power, delegation and capture.</h1>
    <p>Move from a three-strategy evolutionary model to voter-level delegation, live paired runs,
    and the published evidence. Every chart states whether its weights are simulated or observed.</p></div>""",
                unsafe_allow_html=True)


def empirical_sample() -> tuple[pd.DataFrame | None, dict | None, str | None]:
    csv_path = ROOT / "data" / "snapshot_sample.csv"
    meta_path = ROOT / "data" / "snapshot_meta.json"
    if not csv_path.exists() or not meta_path.exists():
        return None, None, "No verified Snapshot sample is available yet."
    try:
        sample = verify_saved_sample(csv_path, meta_path)
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        return sample, meta, None
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        return None, None, f"Snapshot sample validation failed: {exc}"


def ode_tab() -> None:
    st.markdown('<div class="lab-kicker">01 / Analytical model</div>', unsafe_allow_html=True)
    st.header("ODE and 2-simplex")
    st.caption("Parameter changes affect the nonlinear replicator field. Equilibrium count can change.")
    with st.form("ode_form"):
        cols = st.columns(5)
        c_v = cols[0].slider("Voting cost · c_v", 0.0, 1.2, 0.4, 0.02)
        alpha = cols[1].slider("Colluder attraction · α", 0.2, 3.0, 1.5, 0.05)
        reward = cols[2].slider("Capture reward · R", 0.0, 5.0, 2.5, 0.1)
        loss = cols[3].slider("Delegate loss · l_d", 0.0, 2.0, 0.6, 0.05)
        gamma = cols[4].slider("Participation · γ", 0.1, 1.0, 0.9, 0.02)
        run = st.form_submit_button("Compute field and equilibria", type="primary")
    if run:
        params = replace(ModelParams(), c_v=c_v, alpha=alpha, R=reward, l_d=loss, gamma=gamma)
        with st.spinner("Solving the nonlinear field…"):
            equilibria = find_equilibria_and_stability(params)
            fig, ax = plt.subplots(figsize=(8.8, 7.6), dpi=120)
            plot_simplex(ax, params, "Current parameter field", legend=True)
            st.session_state["ode_result"] = (fig, equilibria, params)
    if "ode_result" not in st.session_state:
        st.markdown('<div class="lab-note">Run the analytical model to inspect equilibria and trajectories. '
                    'The published default simplex is available in Research results.</div>',
                    unsafe_allow_html=True)
        return
    fig, equilibria, params = st.session_state["ode_result"]
    left, right = st.columns([1.35, 1])
    with left:
        st.pyplot(fig, width="stretch")
        st.caption("Simplex coordinates are A, D, C. Arrows show the local direction of change.")
    with right:
        st.metric("Equilibria found", len(equilibria))
        frame = pd.DataFrame([{"Type": eq.kind, "A": eq.x_A, "D": eq.x_D,
                               "C": eq.x_C, "LASE": eq.is_lase,
                               "ESS probe": eq.is_ess, "Residual": eq.residual}
                              for eq in equilibria])
        st.dataframe(frame, width="stretch", hide_index=True)
        st.caption("LASE uses the local Jacobian. ESS is a finite numerical probe, not a general proof.")


def network_tab() -> None:
    st.markdown('<div class="lab-kicker">02 / Delegation explorer</div>', unsafe_allow_html=True)
    st.header("One round, every route visible")
    st.caption("Node size reflects simulated token weight. The pale network shows trust links; arrows show selected delegation.")
    with st.form("network_form"):
        c1, c2, c3 = st.columns(3)
        n = c1.slider("Wallets", 25, 80, 45, 1)
        scenario = c2.selectbox("Voting rule", SCENARIOS, format_func=lambda x: SCENARIO_NAMES[x])
        seed = c3.number_input("Seed", 0, 9999, 7, 1)
        run = st.form_submit_button("Run one delegation round", type="primary")
    if run:
        network, strategies, round_seed = paired_initial_state(n, "healthy_start", int(seed))
        result = run_delegation_round(network, strategies, scenario, np.random.default_rng(round_seed))
        st.session_state["network_result"] = (network, strategies, result, int(seed), scenario)
    if "network_result" not in st.session_state:
        st.markdown('<div class="lab-note">Choose a network size and rule, then run one round to inspect routes.</div>',
                    unsafe_allow_html=True)
        return
    network, strategies, result, seed, scenario = st.session_state["network_result"]
    selected = st.number_input("Inspect wallet", 0, network.n - 1, 0, 1, key="selected_wallet")
    weights = result.vp_eff
    total = result.total_vote_weight
    v_a = float(weights[strategies == A].sum()) / total
    v_c = float(weights[strategies == C].sum()) / total
    metrics = voting_metrics(weights)
    cols = st.columns(5)
    for col, label, value in zip(cols,
                                 ("A vote share", "C vote share", "Unresolved", "Nakamoto", "Gini · all"),
                                 (f"{v_a:.1%}", f"{v_c:.1%}", f"{result.stuck_power / total:.1%}",
                                  f"{metrics.nakamoto:.0f}", f"{metrics.gini_all:.3f}")):
        col.metric(label, value)
    left, right = st.columns([1.5, 1])
    with left:
        fig = delegation_figure(network, strategies, result, seed, int(selected))
        st.pyplot(fig, width="stretch")
        plt.close(fig)
    with right:
        route = delegation_path(result, int(selected))
        st.subheader(f"Wallet {selected}")
        st.write(f"**Strategy:** {('A', 'D', 'C')[int(strategies[selected])]}")
        st.write(f"**Simulated token share:** {network.token_weights[selected]:.3%}")
        st.write(f"**Selected route:** {' → '.join(map(str, route))}")
        st.write(f"**Root:** {int(result.root[selected])} · **Depth:** {int(result.depth[selected])}")
        st.write(f"**Effective VP at this node:** {result.vp_eff[selected] / total:.3%}")
        st.caption("Root −1 means unresolved / stuck. It may reflect nonparticipation, a cycle, or cap/depth handling; this view does not assign a cause.")
        node_table = pd.DataFrame({"Wallet": np.arange(network.n), "Strategy": np.array(["A", "D", "C"])[strategies],
                                   "Token share": network.token_weights, "Delegate": result.delegate,
                                   "Root": result.root, "Depth": result.depth})
        st.dataframe(node_table, width="stretch", hide_index=True, height=300)


def live_tab(sample: pd.DataFrame | None, meta: dict | None, sample_error: str | None) -> None:
    st.markdown('<div class="lab-kicker">03 / Live paired experiment</div>', unsafe_allow_html=True)
    st.header("Run three rules from one starting state")
    st.caption("Same seed, trust graph and starting labels across scenarios. The empirical mode replaces only the weight vector.")
    if sample_error:
        st.info(sample_error)
    sources = ["Synthetic Pareto"] + (["Observed Snapshot voter VP"] if sample is not None else [])
    with st.form("live_form"):
        c1, c2, c3 = st.columns(3)
        source = c1.selectbox("Weight source", sources)
        regime = c2.selectbox("Initial regime", list(INITIAL_REGIMES),
                              format_func=lambda x: x.replace("_", " ").title())
        seed = c3.number_input("Paired seed", 0, 9999, 2, 1)
        c4, c5 = st.columns(2)
        n = c4.slider("Wallets", 100, 500, 250, 25)
        rounds = c5.slider("Rounds", 100, 1000, 300, 50)
        run = st.form_submit_button("Run paired simulation", type="primary")
    if run:
        source_key = meta["csv_sha256"] if source == "Observed Snapshot voter VP" else "pareto-1.25"
        key = (source_key, regime, int(seed), n, rounds)
        if st.session_state.get("live_key") != key:
            with st.spinner("Running paired scenarios…"):
                if source == "Observed Snapshot voter VP":
                    network, labels, round_seed, _ = paired_observed_state(n, regime, int(seed), sample.vp.to_numpy())
                else:
                    network, labels, round_seed = paired_initial_state(n, regime, int(seed))
                progress = st.progress(0, text="Preparing shared initial state")
                records = {}
                for index, scenario in enumerate(SCENARIOS, start=1):
                    params_config = json.loads((ROOT / "configs" / f"{scenario}.json").read_text(encoding="utf-8"))
                    params = SimulationParams(**{k: v for k, v in params_config.items()
                                                 if k not in {"scenario", "vote_weight"}})
                    rows = simulate_run(network, labels, scenario, round_seed, rounds, params,
                                        experiment="web_live", init_regime=regime, seed=int(seed))
                    records[scenario] = pd.DataFrame(rows)
                    progress.progress(index / len(SCENARIOS), text=f"{SCENARIO_NAMES[scenario]} complete")
                progress.empty()
                st.session_state["live_key"] = key
                st.session_state["live_result"] = records
                st.session_state["live_source"] = source
    if "live_result" not in st.session_state:
        st.markdown('<div class="lab-note">A run starts only when you press the button. '
                    'The 150 published runs remain unchanged.</div>', unsafe_allow_html=True)
        return
    records = st.session_state["live_result"]
    source = st.session_state["live_source"]
    if source == "Observed Snapshot voter VP" and meta:
        st.markdown(f"<div class='lab-note'>Observed weights: {meta['space']} · "
                    f"{meta['positive_unique_voters']} positive voters. Trust graph, strategies and learning dynamics are simulated.</div>",
                    unsafe_allow_html=True)
    else:
        st.caption("Synthetic Pareto weight source, alpha = 1.25.")
    fig = trajectory_figure(records)
    st.pyplot(fig, width="stretch")
    plt.close(fig)
    summary = []
    for scenario, frame in records.items():
        tail = frame.tail(min(200, len(frame)))
        summary.append({"Rule": SCENARIO_NAMES[scenario], "Tail capture": tail.captured.mean(),
                        "Tail A": tail.x_A_count.mean(), "Tail C": tail.x_C_count.mean(),
                        "Tail Nakamoto": tail.nakamoto.mean(), "Tail Gini": tail.gini_all.mean(),
                        "Quorum failures": int((frame.quorum_met == 0).sum())})
    st.dataframe(pd.DataFrame(summary), width="stretch", hide_index=True)
    st.caption("These are three trajectories for one seed. They are not confidence intervals or the 150-run study.")


def research_tab(meta: dict | None) -> None:
    st.markdown('<div class="lab-kicker">04 / Published evidence</div>', unsafe_allow_html=True)
    st.header("Results and downloadable data")
    st.caption("Phase-3/4 synthetic study and the separate Phase-5 voter-VP sensitivity experiment.")
    if meta:
        fit = meta["tail_fit"]
        cols = st.columns(4)
        cols[0].metric("Observed voters", meta["positive_unique_voters"])
        cols[1].metric("Tail α̂", f"{fit['alpha_hat']:.3f}" if "alpha_hat" in fit else "NA")
        cols[2].metric("95% interval", (f"{fit['alpha_ci95_low']:.3f}–{fit['alpha_ci95_high']:.3f}"
                                         if "alpha_hat" in fit else "NA"))
        cols[3].metric("KS diagnostic", f"{fit['ks']:.3f}" if "alpha_hat" in fit else "NA")
        st.caption(f"Source: {meta['space']} · proposal {meta['proposal_id']}. "
                   "Tail fit describes observed voters only; it is not used as a model input.")
    table_label = st.selectbox("Choose a table", list(TABLES), key="research_table")
    table_path = ROOT / "results" / "tables" / TABLES[table_label]
    if table_path.exists():
        frame = pd.read_csv(table_path)
        st.dataframe(frame, width="stretch", hide_index=True, height=360)
        st.download_button("Download table CSV", table_path.read_bytes(), file_name=table_path.name,
                           mime="text/csv")
        md_path = table_path.with_suffix(".md")
        if md_path.exists():
            with st.expander("Read interpretation and method"):
                st.markdown(md_path.read_text(encoding="utf-8"))
    else:
        st.info("This table is unavailable until its source experiment finishes.")
    figure_label = st.selectbox("Choose a figure", list(FIGURES), key="research_figure")
    figure_path = ROOT / "results" / "figures" / FIGURES[figure_label]
    if figure_path.exists():
        st.image(str(figure_path), caption=f"{figure_label} · 300 DPI report export", width="stretch")
        st.download_button("Download figure PNG", figure_path.read_bytes(), file_name=figure_path.name,
                           mime="image/png")
    st.markdown('<div class="lab-note">The observed-VP experiment changes one input distribution. '
                'It does not measure the full DAO electorate or validate future real-world outcomes.</div>',
                unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(page_title="DAO Governance Lab", layout="wide", initial_sidebar_state="collapsed")
    style()
    header()
    sample, meta, error = empirical_sample()
    tabs = st.tabs(["ODE & simplex", "Delegation graph", "Live simulation", "Research results"],
                   key="workspace_tabs", on_change="rerun")
    if tabs[0].open:
        with tabs[0]:
            ode_tab()
    if tabs[1].open:
        with tabs[1]:
            network_tab()
    if tabs[2].open:
        with tabs[2]:
            live_tab(sample, meta, error)
    if tabs[3].open:
        with tabs[3]:
            research_tab(meta)
    st.divider()
    st.caption("DAO Governance Lab · Local research demo · Simulation results are scenario evidence, not governance advice.")


if __name__ == "__main__":
    main()

