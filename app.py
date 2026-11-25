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
ODE_DEFAULTS = {"ode_c_v": 0.4, "ode_alpha": 1.5, "ode_R": 2.5,
                "ode_l_d": 0.6, "ode_gamma": 0.9}
ODE_PRESETS = {
    "Mặc định": ODE_DEFAULTS,
    "Chi phí bỏ phiếu cao": {**ODE_DEFAULTS, "ode_c_v": 0.7},
    "Phe C hút ủy quyền mạnh": {**ODE_DEFAULTS, "ode_alpha": 2.5},
}
REGIME_NAMES = {
    "healthy_start": "Khởi đầu khỏe · A 70% / D 20% / C 10%",
    "apathy_high": "Thờ ơ cao · A 25% / D 55% / C 20%",
}
FIGURE_INSIGHTS = {
    "01 · ODE simplex": "Điểm khởi đầu khác nhau có thể đi về các vùng cân bằng khác nhau.",
    "02 · ODE sensitivity": "Thay sức hút ủy quyền của phe C làm biến đổi trường động lực.",
    "03 · Basin sensitivity": "Tỷ lệ vùng đi tới thâu tóm nhạy với tham số; đây là ước lượng lưới hữu hạn.",
    "04 · Network trajectories": "Trung vị và khoảng tứ phân vị cho thấy khác biệt giữa các seed.",
    "05 · Paired seeds": "Quadratic có hiện tượng phân cực giữa các seed; trung bình che khuất hai nhánh.",
    "06 · Early indicators": "Chỉ số 50 vòng đầu mô tả diễn biến, chưa chứng minh cơ chế nhân quả.",
    "07 · Scale robustness": "So sánh N=500 và N=1000 cần đọc cùng số seed và điều kiện đầu.",
}


def style() -> None:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Fira+Sans:wght@400;500;600;700&display=swap');
    html, body, [data-testid="stApp"] { font-family: 'Fira Sans', system-ui, sans-serif; }
    h1, h2, h3 { letter-spacing: -0.025em; color: #0F172A; }
    [data-testid="stApp"] { background: #F8FAFC; }
    .block-container { max-width: 1330px; padding-top: .8rem; padding-bottom: 3rem; }
    .lab-hero { background: linear-gradient(120deg,#0F172A 0%,#172D4D 70%,#1F4775 100%);
      color:#FFFFFF; border-radius:16px; padding:20px 26px; margin-bottom:12px; }
    .lab-eyebrow { color:#93C5FD; font: 600 12px 'Fira Code', monospace; letter-spacing:.16em;
      text-transform:uppercase; margin-bottom:7px; }
    .lab-hero h1 { color:#FFFFFF; font-size:1.95rem; line-height:1.12; margin:0 0 7px; }
    .lab-hero p { color:#E2E8F0; max-width:900px; font-size:.96rem; line-height:1.45; margin:0; }
    .lab-glossary { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
      gap:9px; margin:4px 0 11px; }
    .lab-glossary-item { background:#FFFFFF; border:1px solid #CBD5E1; border-radius:10px;
      padding:9px 12px; color:#334155; font-size:.9rem; line-height:1.4; }
    .lab-glossary-item b { color:#0F172A; }
    .lab-chip { display:inline-block; border-radius:999px; padding:3px 9px; font-weight:700;
      font-size:.76rem; letter-spacing:.02em; margin-left:3px; }
    .lab-chip-safe { background:#DCFCE7; color:#14532D; }
    .lab-chip-risk { background:#FEE2E2; color:#7F1D1D; }
    .lab-kicker { font:600 12px 'Fira Code', monospace; letter-spacing:.12em; color:#475569;
      text-transform:uppercase; margin:10px 0 3px; }
    .lab-note { border-left:4px solid #3B82F6; background:#EFF6FF; padding:14px 18px;
      border-radius:0 10px 10px 0; color:#1E3A5F; line-height:1.5; margin:12px 0 20px; }
    .lab-source { color:#334155; font-size:.94rem; line-height:1.5; }
    code { font-family:'Fira Code', ui-monospace, monospace; }
    [data-testid="stHeaderActionElements"] { display:none; }
    button { cursor:pointer; transition: background-color 180ms ease, border-color 180ms ease; }
    button:focus-visible, a:focus-visible { outline:3px solid #F97316 !important; outline-offset:2px; }
    @media (max-width:640px) { .block-container { padding: .8rem 1rem 2rem; }
      .lab-hero { padding:16px 17px; } .lab-hero h1 { font-size:1.5rem; }
      .lab-glossary { grid-template-columns:1fr; gap:5px; }
      .lab-glossary-item { padding:7px 10px; } }
    @media (prefers-reduced-motion:reduce) { button { transition:none; } }
    </style>
    """, unsafe_allow_html=True)


def header() -> None:
    st.markdown("""<div class="lab-hero"><div class="lab-eyebrow">DAO GOVERNANCE / RESEARCH LAB</div>
    <h1>Quyền lực, ủy quyền và thâu tóm DAO</h1>
    <p>Từ mô hình toán đến mạng cử tri, mô phỏng cùng seed và bằng chứng thực nghiệm.
    Mỗi kết quả ghi rõ nguồn trọng số: giả lập hay VP của người đã bỏ phiếu.</p></div>
    <div class="lab-glossary">
      <div class="lab-glossary-item"><b style="color:#0072B2">A · Active</b> — tự nghiên cứu và bỏ phiếu; chịu chi phí <b>cᵥ</b>.</div>
      <div class="lab-glossary-item"><b style="color:#B45309">D · Delegating</b> — ủy quyền lá phiếu để tiết kiệm chi phí.</div>
      <div class="lab-glossary-item"><b style="color:#9D477B">C · Colluding</b> — nhóm thông đồng tìm cách vượt 50% phiếu.</div>
    </div>""",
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
    st.header("Mô hình ODE và tam giác 2-simplex")
    st.caption("Mỗi điểm trong tam giác là một tỷ lệ A/D/C. Tham số thay đổi có thể làm đổi số điểm cân bằng.")
    for key, value in ODE_DEFAULTS.items():
        st.session_state.setdefault(key, value)
    preset_cols = st.columns(3)
    selected_preset = None
    for col, label in zip(preset_cols, ODE_PRESETS):
        if col.button(label, key=f"preset_{label}", width="stretch"):
            selected_preset = label
    if selected_preset:
        st.session_state.update(ODE_PRESETS[selected_preset])
    with st.form("ode_form"):
        cols = st.columns(3)
        c_v = cols[0].slider("Chi phí bỏ phiếu · cᵥ", 0.0, 1.2, step=0.02,
                             key="ode_c_v", help="Chi phí để A tự nghiên cứu và bỏ phiếu; tăng lên có thể làm A kém hấp dẫn.")
        alpha = cols[1].slider("Sức hút phe C · α", 0.2, 3.0, step=0.05,
                               key="ode_alpha", help="Hệ số tăng sức hút của đại biểu thuộc phe C khi D chọn nơi ủy quyền.")
        reward = cols[2].slider("Lợi ích thâu tóm · R", 0.0, 5.0, step=0.1,
                                key="ode_R", help="Lợi ích riêng của phe C khi đề xuất thâu tóm thắng.")
        cols = st.columns(2)
        loss = cols[0].slider("Thiệt hại ủy quyền · l_d", 0.0, 2.0, step=0.05,
                              key="ode_l_d", help="Thiệt hại D chịu nếu phiếu không tới được đại biểu A.")
        gamma = cols[1].slider("Tỷ lệ tham gia · γ", 0.1, 1.0, step=0.02,
                               key="ode_gamma", help="Xác suất một cử tri D tham gia quá trình ủy quyền.")
        run = st.form_submit_button("Tính lại trường động lực", type="primary", key="ode_run")
    if run or selected_preset or "ode_result" not in st.session_state:
        params = replace(ModelParams(), c_v=c_v, alpha=alpha, R=reward, l_d=loss, gamma=gamma)
        with st.spinner("Solving the nonlinear field…"):
            equilibria = find_equilibria_and_stability(params)
            fig, ax = plt.subplots(figsize=(8.8, 7.6), dpi=120)
            plot_simplex(ax, params, "Trường động lực với tham số đang chọn", legend=True)
            st.session_state["ode_result"] = (fig, equilibria, params)
    fig, equilibria, params = st.session_state["ode_result"]
    left, right = st.columns([1.35, 1])
    with left:
        st.pyplot(fig, width="stretch", bbox_inches="tight")
        st.caption("Mũi tên xám chỉ hướng thay đổi; ba đường màu là ba điều kiện đầu ghi trong chú giải.")
    with right:
        st.metric("Điểm cân bằng tìm thấy", len(equilibria),
                  help="Số nghiệm số có thể đổi khi bạn chỉnh tham số; không cố định bằng 6.")
        frame = pd.DataFrame([{"Loại": eq.kind, "A": f"{eq.x_A:.3f}", "D": f"{eq.x_D:.3f}",
                               "C": f"{eq.x_C:.3f}", "LASE": "Có" if eq.is_lase else "Không",
                               "ESS số": "Có" if eq.is_ess else "Không", "Residual": f"{eq.residual:.1e}"}
                              for eq in equilibria])
        st.dataframe(frame, width="stretch", hide_index=True, height=350)
        st.markdown('<div class="lab-note"><b>Cách đọc:</b> LASE là ổn định cục bộ theo Jacobian. '
                    'ESS số chỉ là phép thử hữu hạn, chưa phải chứng minh toán học tổng quát.</div>',
                    unsafe_allow_html=True)


def network_tab() -> None:
    st.markdown('<div class="lab-kicker">02 / Delegation explorer</div>', unsafe_allow_html=True)
    st.header("Một vòng ủy quyền, nhìn rõ đường đi")
    st.caption("Cỡ nút là tỷ trọng token giả lập. Đường xám nhạt là quan hệ tin cậy; mũi tên đậm là ủy quyền đã chọn.")
    with st.form("network_form"):
        c1, c2, c3 = st.columns(3)
        n = c1.slider("Số ví", 25, 80, 45, 1, help="Mạng nhỏ giúp nhìn được từng tuyến ủy quyền.")
        scenario = c2.selectbox("Quy tắc bỏ phiếu", SCENARIOS, index=1,
                                format_func=lambda x: SCENARIO_NAMES[x],
                                help="Cap + Depth giới hạn quyền lực nhận ủy quyền và độ sâu chuỗi.")
        seed = c3.number_input("Seed cố định", 0, 9999, 7, 1,
                               help="Cùng seed tái tạo cùng đồ thị, trọng số và nhãn ban đầu.")
        run = st.form_submit_button("Chạy một vòng ủy quyền", type="primary", key="network_run")
    if run or "network_result" not in st.session_state:
        network, strategies, round_seed = paired_initial_state(n, "healthy_start", int(seed))
        result = run_delegation_round(network, strategies, scenario, np.random.default_rng(round_seed))
        st.session_state["network_result"] = (network, strategies, result, int(seed), scenario)
        candidates = np.flatnonzero((strategies == 1) & (result.delegate >= 0))
        st.session_state["selected_wallet"] = int(candidates[0]) if len(candidates) else 0
    network, strategies, result, seed, scenario = st.session_state["network_result"]
    weights = result.vp_eff
    total = result.total_vote_weight
    v_a = float(weights[strategies == A].sum()) / total
    v_c = float(weights[strategies == C].sum()) / total
    metrics = voting_metrics(weights)
    cols = st.columns(5)
    metric_help = (
        "Tỷ lệ quyền biểu quyết hữu hiệu về phe A trong vòng này.",
        "Tỷ lệ quyền biểu quyết hữu hiệu về phe C trong vòng này.",
        "Tỷ lệ quyền lực chưa tới đại biểu cuối; không suy ra nguyên nhân chỉ từ chỉ số này.",
        "Số đại biểu ít nhất cần liên kết để vượt 50% quyền biểu quyết; càng thấp càng tập trung.",
        "Độ bất bình đẳng quyền biểu quyết hữu hiệu trên toàn bộ ví; gần 1 là rất tập trung.",
    )
    for col, label, value, help_text in zip(cols,
                                 ("Phiếu phe A", "Phiếu phe C", "Chưa phân giải", "Nakamoto", "Gini toàn mạng"),
                                 (f"{v_a:.1%}", f"{v_c:.1%}", f"{result.stuck_power / total:.1%}",
                                  f"{metrics.nakamoto:.0f}", f"{metrics.gini_all:.3f}"), metric_help):
        col.metric(label, value, help=help_text)
    left, right = st.columns([1.5, 1])
    with right:
        st.subheader("Soi đường đi theo ví")
        delegators = np.flatnonzero((strategies == 1) & (result.delegate >= 0))
        stuck_nodes = np.flatnonzero(result.root == -1)
        whale = int(np.argmax(network.token_weights))
        quick = st.columns(3)
        if quick[0].button("Ví D", disabled=not len(delegators), help="Chọn một ví D đã ủy quyền."):
            st.session_state["selected_wallet"] = int(delegators[0])
        if quick[1].button("Bị kẹt", disabled=not len(stuck_nodes), help="Chọn một ví có root = −1."):
            st.session_state["selected_wallet"] = int(stuck_nodes[0])
        if quick[2].button("Cá mập", help="Chọn ví có trọng số token lớn nhất."):
            st.session_state["selected_wallet"] = whale
        selected = st.number_input("Mã ví cần soi", 0, network.n - 1, 0, 1, key="selected_wallet",
                                   help="Có thể nhập mã ví bất kỳ trong mạng để xem tuyến ủy quyền.")
        route = delegation_path(result, int(selected))
        st.markdown(f"**Ví {selected} · Nhóm {('A', 'D', 'C')[int(strategies[selected])]}**")
        st.write(f"Token giả lập: **{network.token_weights[selected]:.3%}** · "
                 f"Quyền phiếu hữu hiệu tại nút: **{result.vp_eff[selected] / total:.3%}**")
        st.write(f"Tuyến đã chọn: **{' → '.join(map(str, route))}**")
        root_label = "Chưa phân giải" if result.root[selected] == -1 else str(int(result.root[selected]))
        depth_label = "—" if result.depth[selected] == -1 else str(int(result.depth[selected]))
        st.write(f"Đại biểu cuối: **{root_label}** · Độ sâu: **{depth_label}**")
        st.caption("'Chưa phân giải' có thể do không tham gia, chu trình, hoặc quy tắc cap/depth. Dữ liệu này không gán nguyên nhân cụ thể.")
    with left:
        fig = delegation_figure(network, strategies, result, seed, int(selected))
        st.pyplot(fig, width="stretch")
        plt.close(fig)
        st.caption("Tuyến tím là đường đi của ví đang soi; vòng tím đánh dấu ví đã chọn.")
    node_table = pd.DataFrame({"Ví": np.arange(network.n),
                               "Nhóm": np.array(["A", "D", "C"])[strategies],
                               "Token": [f"{v:.2%}" for v in network.token_weights],
                               "Ủy quyền tới": [str(int(v)) if v >= 0 else
                                                ("Tự bỏ phiếu" if strategies[i] != 1 else "—")
                                                for i, v in enumerate(result.delegate)],
                               "Đại biểu cuối": [str(int(v)) if v >= 0 else "Chưa phân giải"
                                                 for v in result.root],
                               "Độ sâu": [str(int(v)) if v >= 0 else "—" for v in result.depth]})
    with st.expander("Xem toàn bộ ví trong vòng này"):
        st.dataframe(node_table, width="stretch", hide_index=True, height=300)


def live_tab(sample: pd.DataFrame | None, meta: dict | None, sample_error: str | None) -> None:
    st.markdown('<div class="lab-kicker">03 / Live paired experiment</div>', unsafe_allow_html=True)
    st.header("So sánh ba quy tắc từ cùng trạng thái đầu")
    st.caption("Cùng seed, đồ thị tin cậy và nhãn ban đầu. Chế độ Snapshot chỉ thay véc tơ trọng số phiếu.")
    if sample_error:
        st.info(sample_error)
    sources = ["Synthetic Pareto"] + (["Observed Snapshot voter VP"] if sample is not None else [])
    with st.form("live_form"):
        c1, c2, c3 = st.columns(3)
        source = c1.selectbox("Nguồn trọng số", sources, help="Pareto là dữ liệu giả lập; Snapshot lấy VP của những ví đã bỏ phiếu.")
        regime = c2.selectbox("Trạng thái đầu", list(INITIAL_REGIMES),
                              format_func=lambda x: REGIME_NAMES[x])
        seed = c3.number_input("Seed ghép cặp", 0, 9999, 2, 1)
        c4, c5 = st.columns(2)
        n = c4.slider("Số ví", 100, 500, 250, 25)
        rounds = c5.slider("Số vòng", 100, 1000, 300, 50)
        run = st.form_submit_button("Chạy mô phỏng ghép cặp", type="primary")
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
        st.markdown('<div class="lab-note">Bấm chạy để tạo một bộ ba quỹ đạo mới. '
                    'Bộ 150 lượt nghiên cứu đã công bố không thay đổi.</div>', unsafe_allow_html=True)
        return
    records = st.session_state["live_result"]
    source = st.session_state["live_source"]
    if source == "Observed Snapshot voter VP" and meta:
        st.markdown(f"<div class='lab-note'>Observed weights: {meta['space']} · "
                    f"{meta['positive_unique_voters']} positive voters. Trust graph, strategies and learning dynamics are simulated.</div>",
                    unsafe_allow_html=True)
    else:
        st.caption("Synthetic Pareto weight source, alpha = 1.25.")
    summary = []
    for scenario, frame in records.items():
        tail = frame.tail(min(200, len(frame)))
        capture = 100 * tail.captured.mean()
        summary.append({"Quy tắc": SCENARIO_NAMES[scenario], "Thâu tóm": capture,
                        "Phe A": 100 * tail.x_A_count.mean(), "Phe C": 100 * tail.x_C_count.mean(),
                        "Nakamoto": tail.nakamoto.mean(), "Gini": tail.gini_all.mean(),
                        "Vòng thiếu quorum": int((frame.quorum_met == 0).sum())})
    st.subheader("Kết quả giai đoạn cuối")
    display = pd.DataFrame(summary)
    display.insert(2, "Mức thâu tóm", np.where(display["Thâu tóm"] >= 50,
                                              "≥50% vòng cuối", "<50% vòng cuối"))
    st.dataframe(display, width="stretch", hide_index=True,
                 column_config={name: st.column_config.NumberColumn(name, format="%.1f%%")
                                for name in ("Thâu tóm", "Phe A", "Phe C")})
    fig = trajectory_figure(records)
    st.pyplot(fig, width="stretch")
    plt.close(fig)
    st.caption("Ba quỹ đạo của một seed, không phải khoảng tin cậy hay kết quả của bộ 150 lượt.")


def research_tab(meta: dict | None) -> None:
    st.markdown('<div class="lab-kicker">04 / Published evidence</div>', unsafe_allow_html=True)
    st.header("Bằng chứng nghiên cứu và dữ liệu tải về")
    st.caption("Hai nhánh bằng chứng độc lập: 150 lượt mô phỏng giả lập và 30 lượt nhạy cảm với VP Snapshot.")
    st.subheader("A · Nghiên cứu giả lập")
    st.markdown('<div class="lab-note">150 lượt mô phỏng · N=500 · 1.000 vòng, cùng seed giữa ba quy tắc. '
                'Đọc tỷ lệ thâu tóm theo từng trạng thái đầu và kiểm định ghép cặp.</div>',
                unsafe_allow_html=True)
    table_options = list(TABLES)[:3]
    table_label = st.selectbox("Bảng nghiên cứu giả lập", table_options, key="research_table")
    render_research_table(table_label)
    st.subheader("B · Độ nhạy với VP của cử tri Snapshot")
    if meta:
        fit = meta["tail_fit"]
        cols = st.columns(4)
        cols[0].metric("Cử tri quan sát", meta["positive_unique_voters"])
        cols[1].metric("Tail index (alpha-hat)", f"{fit['alpha_hat']:.3f}" if "alpha_hat" in fit else "NA")
        cols[2].metric("Khoảng 95%", (f"{fit['alpha_ci95_low']:.3f}–{fit['alpha_ci95_high']:.3f}"
                                         if "alpha_hat" in fit else "NA"))
        cols[3].metric("Chỉ số KS", f"{fit['ks']:.3f}" if "alpha_hat" in fit else "NA")
        st.caption(f"Nguồn: {meta['space']} · đề xuất {meta['proposal_id']}. "
                   "Ước lượng đuôi mô tả người đã bỏ phiếu, không đi vào mô hình.")
    render_research_table("04 · Snapshot VP sensitivity")
    st.subheader("Hình từ báo cáo")
    figure_label = st.selectbox("Chọn hình", list(FIGURES), key="research_figure")
    figure_path = ROOT / "results" / "figures" / FIGURES[figure_label]
    if figure_path.exists():
        st.markdown(f"<div class='lab-note'><b>Cách đọc:</b> {FIGURE_INSIGHTS[figure_label]}</div>",
                    unsafe_allow_html=True)
        st.image(str(figure_path), caption=f"{figure_label} · xuất báo cáo 300 DPI", width=740)
        st.download_button("Tải hình PNG", figure_path.read_bytes(), file_name=figure_path.name,
                           mime="image/png")
    st.markdown('<div class="lab-note">Thí nghiệm VP quan sát chỉ thay phân phối trọng số đầu vào. '
                'Nó không đại diện toàn bộ cử tri DAO hoặc kiểm chứng kết cục tương lai.</div>',
                unsafe_allow_html=True)


def render_research_table(table_label: str) -> None:
    """Show a readable scientific table with the original CSV available for download."""
    table_path = ROOT / "results" / "tables" / TABLES[table_label]
    if table_path.exists():
        frame = pd.read_csv(table_path)
        display = frame.copy()
        if "p_value_holm" in frame:
            display["Ý nghĩa 5%"] = np.where(frame.p_value_holm < 0.05, "Có", "Không")
        elif "holm_p" in frame:
            display["Ý nghĩa 5%"] = np.where(frame.holm_p < 0.05, "Có", "Không")
        if table_label.startswith("01"):
            display = display.loc[(display.experiment == "main") &
                                  (display.N == 500) & (display.metric == "capture_rate"),
                                  ["init_regime", "scenario", "n_seeds", "tail_mean", "tail_median"]]
            display = display.rename(columns={"init_regime": "Trạng thái đầu", "scenario": "Quy tắc",
                                              "n_seeds": "Số seed", "tail_mean": "TB cuối",
                                              "tail_median": "Trung vị cuối"})
            display["Quy tắc"] = display["Quy tắc"].map(SCENARIO_NAMES)
            for name in ("TB cuối", "Trung vị cuối"):
                display[name] = display[name].map(lambda x: f"{x:.1%}")
        elif table_label.startswith("02"):
            display = display[["init_regime", "comparison", "metric", "mean_diff",
                               "p_value_holm", "Ý nghĩa 5%"]]
            display = display.rename(columns={"init_regime": "Trạng thái đầu",
                                              "comparison": "So sánh", "metric": "Chỉ số",
                                              "mean_diff": "Chênh lệch TB", "p_value_holm": "p Holm"})
        elif table_label.startswith("03"):
            display = display[["init_regime", "scenario", "n_seeds", "early_capture_rate_mean",
                               "early_nakamoto_mean", "early_gini_all_mean"]]
            display = display.rename(columns={"init_regime": "Trạng thái đầu",
                                              "scenario": "Quy tắc", "n_seeds": "Số seed",
                                              "early_capture_rate_mean": "Thâu tóm 50 vòng đầu",
                                              "early_nakamoto_mean": "Nakamoto đầu",
                                              "early_gini_all_mean": "Gini đầu"})
            display["Quy tắc"] = display["Quy tắc"].map(SCENARIO_NAMES)
            display["Thâu tóm 50 vòng đầu"] = display["Thâu tóm 50 vòng đầu"].map(lambda x: f"{x:.1%}")
        else:
            display = display[["comparison", "metric", "mean_paired_diff", "holm_p", "Ý nghĩa 5%"]]
            display = display.rename(columns={"comparison": "So sánh", "metric": "Chỉ số",
                                              "mean_paired_diff": "Chênh lệch TB", "holm_p": "p Holm"})
        if "Trạng thái đầu" in display:
            display["Trạng thái đầu"] = display["Trạng thái đầu"].map(
                {"healthy_start": "Khởi đầu khỏe", "apathy_high": "Thờ ơ cao"})
        formatted = display.style
        if "Ý nghĩa 5%" in display:
            formatted = formatted.map(
                lambda value: "background-color:#DCFCE7;color:#14532D;font-weight:700"
                if value == "Có" else "", subset=["Ý nghĩa 5%"])
        st.dataframe(formatted, width="stretch", hide_index=True, height=320,
                     column_config={name: st.column_config.NumberColumn(name, format="%.4f")
                                    for name in ("Chênh lệch TB", "p Holm") if name in display})
        with st.expander("Xem tất cả cột dữ liệu gốc"):
            st.dataframe(frame, width="stretch", hide_index=True, height=320)
        st.download_button("Tải dữ liệu CSV", table_path.read_bytes(), file_name=table_path.name,
                           mime="text/csv")
        md_path = table_path.with_suffix(".md")
        if md_path.exists():
            with st.expander("Xem cách đọc và phương pháp"):
                content = md_path.read_text(encoding="utf-8")
                # Keep the written interpretation, but avoid duplicating the full CSV table.
                st.markdown(content.split("\n|", 1)[0])
    else:
        st.info("Bảng chưa sẵn sàng vì thí nghiệm nguồn chưa hoàn tất.")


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
    st.caption("DAO Governance Lab · Trình diễn nghiên cứu cục bộ · Kết quả mô phỏng là bằng chứng theo kịch bản.")


if __name__ == "__main__":
    main()

