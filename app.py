"""DAO Governance Lab — local interactive research dashboard."""

from __future__ import annotations

import json
import sys
import time
from dataclasses import replace
from html import escape
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.delegation_graph import A, C, run_delegation_round  # noqa: E402
from dao_egt.math_model import ModelParams, find_equilibria_and_stability, integrate_trajectory  # noqa: E402
from dao_egt.metrics import voting_metrics  # noqa: E402
from dao_egt.simulation import outcome_from_votes  # noqa: E402
from dao_egt.simulation import (INITIAL_REGIMES, SimulationParams, paired_initial_state,
                                simulate_run)  # noqa: E402
from dao_egt.snapshot_data import verify_saved_sample  # noqa: E402
from dao_egt.snapshot_sensitivity import paired_observed_state  # noqa: E402
from dao_egt.web_views import delegation_path  # noqa: E402
from web_charts import (live_figures, network_figure, paired_seeds_figure, round_bars,
                        simplex_figure)  # noqa: E402

SCENARIOS = ("baseline", "cap_depth", "quadratic")
SCENARIO_NAMES = {"baseline": "Cơ bản", "cap_depth": "Giới hạn + độ sâu",
                  "quadratic": "Căn bậc hai"}
FIGURES = {
    "01 · Tam giác ODE": "fig01_simplex_default.png",
    "02 · Độ nhạy ODE": "fig02_simplex_sweep_alpha.png",
    "03 · Độ nhạy miền hút": "fig03_ode_sensitivity_basin.png",
    "04 · Quỹ đạo mạng": "fig04_network_trajectories_main.png",
    "05 · Seed ghép cặp": "fig05_bimodality_paired_seeds.png",
    "06 · Chỉ báo sớm": "fig06_concentration_and_early_mechanism.png",
    "07 · Độ bền theo quy mô": "fig07_scale_robustness.png",
}
TABLES = {
    "01 · Tổng hợp": "table01_main_summary.csv",
    "02 · Kiểm định ghép cặp": "table02_paired_tests.csv",
    "03 · Chẩn đoán sớm": "table03_early_mechanism.csv",
    "04 · Độ nhạy VP Snapshot": "table04_snapshot_sensitivity.csv",
}
ODE_DEFAULTS = {"ode_c_v": 0.4, "ode_alpha": 1.5, "ode_R": 2.5,
                "ode_l_d": 0.6, "ode_gamma": 0.9, "ode_start_a": 0.7,
                "ode_start_c": 0.1}
ODE_PRESETS = {
    "Mặc định": ODE_DEFAULTS,
    "Chi phí bỏ phiếu cao": {**ODE_DEFAULTS, "ode_c_v": 0.7},
    "Phe C hút ủy quyền mạnh": {**ODE_DEFAULTS, "ode_alpha": 2.5},
}
REGIME_NAMES = {
    "healthy_start": "Khởi đầu khỏe · A 70% / D 20% / C 10%",
    "apathy_high": "Thờ ơ cao · A 25% / D 55% / C 20%",
}
METRIC_NAMES = {
    "tail_capture_rate": "Thâu tóm hậu kỳ",
    "tail_mean_x_A_count": "Tỷ lệ A hậu kỳ",
    "tail_mean_nakamoto": "Nakamoto hậu kỳ",
    "tail_mean_gini_all": "Gini hậu kỳ",
    "tail_mean_shannon_entropy_norm": "Entropy hậu kỳ",
    "capture_rate": "Tỷ lệ thâu tóm",
    "active_A_share": "Tỷ lệ A hoạt động",
    "nakamoto": "Nakamoto",
    "gini_all": "Gini toàn mạng",
    "entropy_norm": "Entropy chuẩn hóa",
}
PHASE6_RULE_NAMES = {**SCENARIO_NAMES, "no_delegation": "Không ủy quyền",
                     "cap_only": "Chỉ giới hạn VP", "depth_only": "Chỉ giới hạn độ sâu"}
PHASE6_METRIC_NAMES = {"V_tot_share": "VP tham gia", "stuck_share": "VP chưa tới đích",
                       "d_rerouted_to_c_share": "D dự phòng → C",
                       "captured": "Thâu tóm", "x_A_count": "Chiến lược A",
                       "nakamoto": "Nakamoto", "gini_all": "Gini toàn mạng",
                       "shannon_entropy_norm": "Entropy chuẩn hóa"}
FIGURE_INSIGHTS = {
    "01 · Tam giác ODE": "Điểm khởi đầu khác nhau có thể đi về các vùng cân bằng khác nhau.",
    "02 · Độ nhạy ODE": "Thay sức hút ủy quyền của phe C làm biến đổi trường động lực.",
    "03 · Độ nhạy miền hút": "Tỷ lệ vùng đi tới thâu tóm nhạy với tham số; đây là ước lượng lưới hữu hạn.",
    "04 · Quỹ đạo mạng": "Trung vị và khoảng tứ phân vị cho thấy khác biệt giữa các seed.",
    "05 · Seed ghép cặp": "Quy tắc căn bậc hai có kết quả phân cực giữa các seed; trung bình che khuất hai nhánh.",
    "06 · Chỉ báo sớm": "Chỉ số 50 vòng đầu mô tả diễn biến, chưa chứng minh cơ chế nhân quả.",
    "07 · Độ bền theo quy mô": "So sánh N=500 và N=1000 cần đọc cùng số seed và điều kiện đầu.",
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
    .lab-steps { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:8px;
      margin:6px 0 12px; }
    .lab-step { background:#FFFFFF; border:1px solid #CBD5E1; border-radius:10px;
      padding:10px 12px; color:#334155; font-size:.88rem; line-height:1.4; }
    .lab-step b { display:block; color:#0F172A; margin-bottom:4px; }
    .lab-chip { display:inline-block; border-radius:999px; padding:3px 9px; font-weight:700;
      font-size:.76rem; letter-spacing:.02em; margin-left:3px; }
    .lab-chip-safe { background:#DCFCE7; color:#14532D; }
    .lab-chip-risk { background:#FEE2E2; color:#7F1D1D; }
    .lab-kicker { font:600 12px 'Fira Code', monospace; letter-spacing:.12em; color:#475569;
      text-transform:uppercase; margin:10px 0 3px; }
    .lab-note { border-left:4px solid #3B82F6; background:#EFF6FF; padding:14px 18px;
      border-radius:0 10px 10px 0; color:#1E3A5F; line-height:1.5; margin:12px 0 20px; }
    .lab-source { color:#334155; font-size:.94rem; line-height:1.5; }
    .lab-table-wrap { max-width:100%; overflow-x:auto; border:1px solid #CBD5E1;
      border-radius:10px; background:#FFFFFF; margin:10px 0; }
    .lab-evidence-table { width:100%; min-width:640px; table-layout:fixed;
      border-collapse:collapse; font-size:.86rem; }
    .lab-evidence-table th, .lab-evidence-table td { padding:9px 11px; border-bottom:1px solid #E2E8F0;
      overflow-wrap:anywhere; }
    .lab-evidence-table th { color:#1E3A5F; background:#EAF1FA; text-align:left; font-weight:700; }
    .lab-evidence-table td.lab-num { text-align:right; font-family:'Fira Code',ui-monospace,monospace;
      font-size:.82rem; white-space:nowrap; }
    .lab-evidence-table tr:last-child td { border-bottom:0; }
    .lab-evidence-table tbody tr:nth-child(even) { background:#F8FAFC; }
    code { font-family:'Fira Code', ui-monospace, monospace; }
    [data-testid="stHeaderActionElements"] { display:none; }
    button { cursor:pointer; transition: background-color 180ms ease, border-color 180ms ease; }
    button:focus-visible, a:focus-visible { outline:3px solid #F97316 !important; outline-offset:2px; }
    @media (max-width:640px) { .block-container { padding: .8rem 1rem 2rem; }
      .lab-hero { padding:16px 17px; } .lab-hero h1 { font-size:1.5rem; }
      .lab-glossary { grid-template-columns:1fr; gap:5px; }
      .lab-glossary-item { padding:7px 10px; } .lab-steps { grid-template-columns:1fr 1fr; } }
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
    with st.expander("Hiểu mô hình trong 30 giây", expanded=False):
        st.markdown("""<div class="lab-steps">
          <div class="lab-step"><b>1 · Ủy quyền</b>Ví D chọn láng giềng tin cậy; C có sức hút theo hệ số α trong quy tắc chọn đại biểu.</div>
          <div class="lab-step"><b>2 · Kiểm phiếu</b>Sau khi đủ túc số, C thắng nếu phiếu C vượt 50% tổng phiếu A+C đã được kiểm.</div>
          <div class="lab-step"><b>3 · Tính lời/lỗ</b>A trả chi phí cᵥ; D có thể chịu thiệt hại khi phiếu không tới A; C hưởng R khi thâu tóm.</div>
          <div class="lab-step"><b>4 · Đổi chiến lược</b>Một phần cử tri so lời/lỗ với láng giềng qua quy tắc Fermi rồi có thể đổi nhóm.</div>
        </div>""", unsafe_allow_html=True)
        st.caption("LASE: ổn định cục bộ; ESS số: phép thử hữu hạn. Nakamoto: số đại biểu ít nhất "
                   "để vượt nửa quyền phiếu. Gini: mức bất bình đẳng quyền phiếu, từ 0 đến gần 1.")


def empirical_sample() -> tuple[pd.DataFrame | None, dict | None, str | None]:
    csv_path = ROOT / "data" / "snapshot_sample.csv"
    meta_path = ROOT / "data" / "snapshot_meta.json"
    if not csv_path.exists() or not meta_path.exists():
        return None, None, "Chưa có mẫu VP Snapshot đã được kiểm tra."
    try:
        sample = verify_saved_sample(csv_path, meta_path)
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        return sample, meta, None
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        return None, None, f"Kiểm tra mẫu Snapshot thất bại: {exc}"


def ode_tab() -> None:
    st.markdown('<div class="lab-kicker">01 / Mô hình giải tích</div>', unsafe_allow_html=True)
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
        initial_cols = st.columns(2)
        start_a = initial_cols[0].slider("Tỷ lệ A ban đầu", 0.0, 1.0, step=0.01,
                                         key="ode_start_a", help="Tỷ lệ nhóm A tại điểm khởi đầu tự chọn.")
        start_c = initial_cols[1].slider("Tỷ lệ C ban đầu", 0.0, 1.0, step=0.01,
                                         key="ode_start_c", help="D được tính tự động bằng 1 − A − C.")
        run = st.form_submit_button("Tính lại trường động lực", type="primary", key="ode_run")
    valid_start = start_a + start_c <= 1 + 1e-9
    if not valid_start:
        st.error("Tỷ lệ A + C phải không vượt 100%. Hãy giảm một trong hai thanh rồi tính lại.")
        return
    if run or selected_preset or "ode_result" not in st.session_state:
        params = replace(ModelParams(), c_v=c_v, alpha=alpha, R=reward, l_d=loss, gamma=gamma)
        initial = (float(start_a), float(max(0, 1 - start_a - start_c)), float(start_c))
        with st.spinner("Đang giải trường động lực…"):
            started = time.perf_counter()
            equilibria = find_equilibria_and_stability(params)
            fig = simplex_figure(params, equilibria, initial)
            _, custom_path = integrate_trajectory(initial, params, t_end=120, num_points=350)
            st.session_state["ode_result"] = (fig, equilibria, params, initial,
                                               custom_path[-1], time.perf_counter() - started)
    if "ode_result" not in st.session_state:
        return
    fig, equilibria, params, initial, destination, elapsed = st.session_state["ode_result"]
    safe_lase = [eq for eq in equilibria if eq.is_lase and eq.x_C < 0.5]
    capture_lase = [eq for eq in equilibria if eq.is_lase and eq.x_C > 0.9]
    if safe_lase and capture_lase:
        regime_text = "Có ít nhất hai điểm hút cục bộ: một phía A/D và một phía C. Kết cục phụ thuộc điểm khởi đầu."
    elif capture_lase:
        regime_text = "Có điểm hút cục bộ gần đỉnh C; danh sách nghiệm số chưa đủ chứng minh mọi điểm khởi đầu đều tới C."
    elif safe_lase:
        regime_text = "Có điểm hút cục bộ phía A/D; chưa thể suy ra mọi điểm khởi đầu đều an toàn."
    else:
        regime_text = "Chưa thấy điểm hút cục bộ thuộc hai nhóm trên trong các nghiệm số vừa tìm."
    st.markdown(f"<div class='lab-note'><b>Chẩn đoán từ lần tính này:</b> {regime_text} "
                f"Quỹ đạo tự chọn đi tới A={destination[0]:.1%}, D={destination[1]:.1%}, "
                f"C={destination[2]:.1%} sau thời gian mô hình 120. "
                f"Tính trực tiếp trong {elapsed * 1000:.0f} ms.</div>", unsafe_allow_html=True)
    left, right = st.columns([1.35, 1])
    with left:
        st.plotly_chart(fig, width="stretch", key="ode_plot", config={"displaylogo": False})
        st.caption("Rê chuột để xem A/D/C; kéo vùng để phóng to; bấm chú giải để ẩn/hiện quỹ đạo.")
    with right:
        st.metric("Điểm cân bằng tìm thấy", len(equilibria),
                  help="Số nghiệm số có thể đổi khi bạn chỉnh tham số; không cố định bằng 6.")
        frame = pd.DataFrame([{"Loại": {"vertex": "Đỉnh", "edge": "Cạnh", "interior": "Nội miền"}[eq.kind],
                               "A": f"{eq.x_A:.3f}", "D": f"{eq.x_D:.3f}",
                               "C": f"{eq.x_C:.3f}", "LASE": "Có" if eq.is_lase else "Không",
                               "ESS số": "Có" if eq.is_ess else "Không", "Sai số dư": f"{eq.residual:.1e}"}
                              for eq in equilibria])
        st.dataframe(frame, width="stretch", hide_index=True, height=350)
        st.markdown('<div class="lab-note"><b>Cách đọc:</b> LASE là ổn định cục bộ theo Jacobian. '
                    'ESS số chỉ là phép thử hữu hạn, chưa phải chứng minh toán học tổng quát.</div>',
                    unsafe_allow_html=True)


def network_tab() -> None:
    st.markdown('<div class="lab-kicker">02 / Khám phá ủy quyền</div>', unsafe_allow_html=True)
    st.header("Một vòng ủy quyền, nhìn rõ đường đi")
    st.caption("Cỡ nút là tỷ trọng token giả lập. Đường xám nhạt là quan hệ tin cậy; mũi tên đậm là ủy quyền đã chọn.")
    with st.form("network_form"):
        c1, c2, c3 = st.columns(3)
        n = c1.slider("Số ví", 25, 80, 45, 1, help="Mạng nhỏ giúp nhìn được từng tuyến ủy quyền.")
        scenario = c2.selectbox("Quy tắc bỏ phiếu", SCENARIOS, index=1,
                                format_func=lambda x: SCENARIO_NAMES[x],
                                help="Quy tắc giới hạn quyền lực nhận ủy quyền và độ sâu chuỗi.")
        seed = c3.number_input("Seed cố định", 0, 9999, 7, 1,
                               help="Cùng seed tái tạo cùng đồ thị, trọng số và nhãn ban đầu.")
        run = st.form_submit_button("Chạy một vòng ủy quyền", type="primary", key="network_run")
    if run or "network_result" not in st.session_state:
        started = time.perf_counter()
        network, strategies, round_seed = paired_initial_state(n, "healthy_start", int(seed))
        result = run_delegation_round(network, strategies, scenario, np.random.default_rng(round_seed))
        st.session_state["network_result"] = (network, strategies, result, int(seed), scenario,
                                               time.perf_counter() - started)
        candidates = np.flatnonzero((strategies == 1) & (result.delegate >= 0))
        st.session_state["selected_wallet"] = int(candidates[0]) if len(candidates) else 0
        st.session_state["network_click"] = None
    network, strategies, result, seed, scenario, elapsed = st.session_state["network_result"]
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
    if np.isfinite(metrics.nakamoto) and metrics.nakamoto <= 3:
        st.caption("Nakamoto thấp nghĩa là rất ít đại biểu đủ nắm hơn nửa quyền phiếu hữu hiệu, "
                   "kể cả khi phần lớn quyền phiếu đang ở phe A.")
    vote_a = float(weights[strategies == A].sum())
    vote_c = float(weights[strategies == C].sum())
    outcome, _, _ = outcome_from_votes(vote_a, vote_c, total)
    outcome_name = {"capture": "phe C thâu tóm", "good": "đề xuất tốt thắng",
                    "no_quorum": "thiếu túc số"}[outcome]
    margin = abs(vote_a - vote_c) / max(vote_a + vote_c, 1e-12)
    whale_delegate = int(np.argmax(weights))
    concentration = (f"Một đại biểu nhóm {('A', 'D', 'C')[int(strategies[whale_delegate])]} "
                     "đang giữ hơn nửa quyền phiếu hữu hiệu."
                     if metrics.nakamoto == 1 else
                     f"Cần ít nhất {int(metrics.nakamoto)} đại biểu để vượt nửa quyền phiếu hữu hiệu.")
    st.markdown(f"<div class='lab-note'><b>Chẩn đoán vòng này:</b> {outcome_name.capitalize()} "
                f"(cách biệt A–C bằng {margin:.1%} số phiếu đã kiểm). {concentration} "
                f"Đã tính trong {elapsed * 1000:.0f} ms · Seed #{seed} · N={network.n}.</div>",
                unsafe_allow_html=True)
    left, right = st.columns([1.5, 1])
    selected_for_plot = int(st.session_state.get("selected_wallet", 0))
    with left:
        fig = network_figure(network, strategies, result, seed, selected_for_plot)
        event = st.plotly_chart(fig, width="stretch", key="network_plot", on_select="rerun",
                                selection_mode="points", config={"displaylogo": False})
        points = event.selection.points if event else []
        if points and "customdata" in points[0]:
            data = points[0]["customdata"]
            clicked = int(data[0] if isinstance(data, (list, tuple)) else data)
            if st.session_state.get("network_click") != clicked:
                st.session_state["network_click"] = clicked
                st.session_state["selected_wallet"] = clicked
                st.rerun()
        st.caption("Rê chuột xem chi tiết ví; bấm một nút để chọn; kéo để di chuyển, cuộn để phóng to.")
    with right:
        st.subheader("Soi đường đi theo ví")
        delegators = np.flatnonzero((strategies == 1) & (result.delegate >= 0))
        stuck_nodes = np.flatnonzero(result.root == -1)
        whale = int(np.argmax(network.token_weights))
        quick = st.columns(3)
        if quick[0].button("Ví D", disabled=not len(delegators), help="Chọn một ví D đã ủy quyền."):
            st.session_state["selected_wallet"] = int(delegators[0])
            st.rerun()
        if quick[1].button("Bị kẹt", disabled=not len(stuck_nodes), help="Chọn một ví có root = −1."):
            st.session_state["selected_wallet"] = int(stuck_nodes[0])
            st.rerun()
        if quick[2].button("Cá mập", help="Chọn ví có trọng số token lớn nhất."):
            st.session_state["selected_wallet"] = whale
            st.rerun()
        selected = st.number_input("Mã ví cần soi", min_value=0, max_value=network.n - 1,
                                   step=1, key="selected_wallet",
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
    st.markdown('<div class="lab-kicker">03 / Mô phỏng ghép cặp</div>', unsafe_allow_html=True)
    st.header("So sánh ba quy tắc từ cùng trạng thái đầu")
    st.caption("Cùng seed, đồ thị tin cậy và nhãn ban đầu. Chế độ Snapshot chỉ thay véc tơ trọng số phiếu.")
    if sample_error:
        st.info(sample_error)
    sources = ["Pareto giả lập"] + (["VP cử tri Snapshot"] if sample is not None else [])
    if st.button("Cấu hình demo nhanh · N=100, T=100", key="live_demo_preset"):
        st.session_state["live_n"] = 100
        st.session_state["live_rounds"] = 100
    st.caption("Preset chỉ chọn tham số cho một seed minh họa; bấm Chạy mô phỏng ghép cặp bên dưới. "
               "Không so kết quả 100 vòng với hậu kỳ vòng 800–999 của báo cáo.")
    with st.form("live_form"):
        c1, c2, c3 = st.columns(3)
        source = c1.selectbox("Nguồn trọng số", sources, help="Pareto là dữ liệu giả lập; Snapshot lấy VP của những ví đã bỏ phiếu.")
        regime = c2.selectbox("Trạng thái đầu", list(INITIAL_REGIMES),
                              format_func=lambda x: REGIME_NAMES[x])
        seed = c3.number_input("Seed ghép cặp", 0, 9999, 2, 1)
        c4, c5 = st.columns(2)
        n = c4.slider("Số ví", 100, 500, 250, 25, key="live_n")
        rounds = c5.slider("Số vòng", 100, 1000, 300, 50, key="live_rounds")
        run = st.form_submit_button("Chạy mô phỏng ghép cặp", type="primary")
    if run:
        source_key = meta["csv_sha256"] if source == "VP cử tri Snapshot" else "pareto-1.25"
        key = (source_key, regime, int(seed), n, rounds)
        if st.session_state.get("live_key") != key:
            with st.spinner("Đang chạy ba quy tắc từ một trạng thái đầu…"):
                started = time.perf_counter()
                if source == "VP cử tri Snapshot":
                    network, labels, round_seed, _ = paired_observed_state(n, regime, int(seed), sample.vp.to_numpy())
                else:
                    network, labels, round_seed = paired_initial_state(n, regime, int(seed))
                progress = st.progress(0, text="Đã chuẩn bị trạng thái đầu ghép cặp")
                records = {}
                for index, scenario in enumerate(SCENARIOS, start=1):
                    params_config = json.loads((ROOT / "configs" / f"{scenario}.json").read_text(encoding="utf-8"))
                    params = SimulationParams(**{k: v for k, v in params_config.items()
                                                 if k not in {"scenario", "vote_weight"}})
                    rows = simulate_run(network, labels, scenario, round_seed, rounds, params,
                                        experiment="web_live", init_regime=regime, seed=int(seed))
                    records[scenario] = pd.DataFrame(rows)
                    progress.progress(index / len(SCENARIOS), text=f"Đã xong {SCENARIO_NAMES[scenario]} · {index}/3")
                progress.empty()
                st.session_state["live_key"] = key
                st.session_state["live_result"] = records
                st.session_state["live_source"] = source
                st.session_state["live_elapsed"] = time.perf_counter() - started
                st.session_state["live_scrub_round"] = 0
    if "live_result" not in st.session_state:
        st.markdown('<div class="lab-note">Bấm chạy để tạo một bộ ba quỹ đạo mới. '
                    'Bộ 150 lượt nghiên cứu đã công bố không thay đổi.</div>', unsafe_allow_html=True)
        return
    records = st.session_state["live_result"]
    source = st.session_state["live_source"]
    _, stored_regime, stored_seed, stored_n, stored_rounds = st.session_state["live_key"]
    st.markdown(f"<div class='lab-note'><b>Đã tính trực tiếp:</b> "
                f"{st.session_state['live_elapsed']:.2f} giây · Seed #{stored_seed} · "
                f"N={stored_n} · T={stored_rounds} · {REGIME_NAMES[stored_regime]}.</div>",
                unsafe_allow_html=True)
    if source == "VP cử tri Snapshot" and meta:
        st.markdown(f"<div class='lab-note'>Trọng số VP quan sát: {meta['space']} · "
                    f"{meta['positive_unique_voters']} cử tri đã bỏ phiếu. "
                    "Đồ thị, nhãn chiến lược và quá trình học vẫn là giả lập.</div>",
                    unsafe_allow_html=True)
    else:
        st.caption("Nguồn trọng số giả lập Pareto, alpha = 1.25.")
    summary = []
    for scenario, frame in records.items():
        tail = frame.tail(min(200, len(frame)))
        capture = 100 * tail.captured.mean()
        summary.append({"Quy tắc": SCENARIO_NAMES[scenario], "Thâu tóm": capture,
                        "Phe A": 100 * tail.x_A_count.mean(), "Phe C": 100 * tail.x_C_count.mean(),
                        "Nakamoto": tail.nakamoto.mean(), "Gini": tail.gini_all.mean(),
                        "Vòng thiếu quorum": int((frame.quorum_met == 0).sum())})
    st.subheader(f"Kết quả {min(200, stored_rounds)} vòng cuối")
    display = pd.DataFrame(summary)
    display.insert(2, "Mức thâu tóm", np.where(display["Thâu tóm"] >= 50,
                                              "≥50% vòng cuối", "<50% vòng cuối"))
    st.dataframe(display, width="stretch", hide_index=True,
                 column_config={name: st.column_config.NumberColumn(name, format="%.1f%%")
                                for name in ("Thâu tóm", "Phe A", "Phe C")})
    first_capture = {}
    for scenario, frame in records.items():
        captured_rounds = frame.loc[frame.captured.eq(1), "round"]
        first_capture[scenario] = (f"vòng {int(captured_rounds.iloc[0])}" if len(captured_rounds)
                                   else "không xảy ra trong lượt này")
    st.markdown("<div class='lab-note'><b>Kết luận lượt chạy:</b> Lần thâu tóm đầu tiên — "
                + "; ".join(f"{SCENARIO_NAMES[s]}: {first_capture[s]}" for s in SCENARIOS)
                + ". Tỷ lệ ở bảng là trung bình giai đoạn cuối của đúng một seed, "
                "không phải kết luận tổng thể.</div>", unsafe_allow_html=True)
    st.subheader("Quỹ đạo tương tác")
    figures = live_figures(records)
    st.plotly_chart(figures[0], width="stretch", key="live_population", config={"displaylogo": False})
    st.caption("Cùng màu là cùng quy tắc; nét liền = A, nét gạch = D, nét chấm = C. "
               "Bấm tên quy tắc trong chú giải để ẩn hoặc hiện cả ba đường.")
    c1, c2 = st.columns(2)
    c1.plotly_chart(figures[1], width="stretch", key="live_nakamoto", config={"displaylogo": False})
    c2.plotly_chart(figures[2], width="stretch", key="live_capture", config={"displaylogo": False})
    st.subheader("Theo dõi từng vòng")
    t = st.slider("Soi trạng thái tại vòng t", 0, stored_rounds - 1, key="live_scrub_round")
    vote_fig, population_fig = round_bars(records, t)
    v1, v2 = st.columns(2)
    v1.plotly_chart(vote_fig, width="stretch", key="live_round_votes", config={"displaylogo": False})
    v2.plotly_chart(population_fig, width="stretch", key="live_round_groups", config={"displaylogo": False})
    outcomes = {"good": "Đề xuất tốt thắng", "capture": "Phe C thâu tóm",
                "no_quorum": "Thiếu túc số"}
    st.dataframe(pd.DataFrame([{"Quy tắc": SCENARIO_NAMES[s],
                                "Kết quả vòng": outcomes[str(records[s].iloc[t].outcome)],
                                "Phiếu A": f"{records[s].iloc[t].v_A_share:.1%}",
                                "Phiếu C": f"{records[s].iloc[t].v_C_share:.1%}",
                                "Chưa phân giải": f"{records[s].iloc[t].stuck_share:.1%}"}
                               for s in SCENARIOS]), width="stretch", hide_index=True)
    st.caption("Ba quỹ đạo của một seed, không phải khoảng tin cậy hay kết quả của bộ 150 lượt.")


def research_tab(meta: dict | None) -> None:
    st.markdown('<div class="lab-kicker">04 / Bằng chứng đã công bố</div>', unsafe_allow_html=True)
    st.header("Bằng chứng nghiên cứu và dữ liệu tải về")
    st.caption("Ba khối kết quả: 150 lượt giả lập; 30 lượt độ nhạy VP Snapshot; "
               "đối chứng sáu quy tắc và quét bốn mức bất bình đẳng ở Giai đoạn 6.")
    st.subheader("A · Nghiên cứu giả lập")
    st.markdown('<div class="lab-note">150 lượt mô phỏng · N=500 hoặc 1.000 · 1.000 vòng, cùng seed giữa ba quy tắc. '
                'Đọc tỷ lệ thâu tóm theo từng trạng thái đầu và kiểm định ghép cặp.</div>',
                unsafe_allow_html=True)
    table_options = list(TABLES)[:3]
    table_label = st.selectbox("Bảng nghiên cứu giả lập", table_options, key="research_table")
    render_research_table(table_label)
    seed_path = ROOT / "results" / "raw" / "phase3_seed_summary.csv"
    if seed_path.exists():
        seed_frame = pd.read_csv(seed_path)
        st.markdown("<div class='lab-note'><b>Ý nghĩa phát hiện:</b> Cùng seed cho ba quy tắc "
                    "giúp nhìn ra các nhánh kết quả khác nhau; trung bình có thể che khuất "
                    "sự phân cực giữa các seed. Đây là so sánh mô phỏng, không phải quan sát DAO thật.</div>",
                    unsafe_allow_html=True)
        r1, r2 = st.columns(2)
        regime = r1.selectbox("Trạng thái đầu của hình ghép cặp", list(INITIAL_REGIMES),
                              format_func=lambda x: REGIME_NAMES[x], key="research_regime")
        metric = r2.selectbox("Chỉ số theo từng seed", ["tail_capture_rate", "tail_mean_nakamoto",
                                                   "tail_mean_gini_all"],
                              format_func=lambda x: {"tail_capture_rate": "Thâu tóm hậu kỳ",
                                                     "tail_mean_nakamoto": "Nakamoto hậu kỳ",
                                                     "tail_mean_gini_all": "Gini hậu kỳ"}[x],
                              key="research_metric")
        st.plotly_chart(paired_seeds_figure(seed_frame, regime, metric), width="stretch",
                        key="research_seed_plot", config={"displaylogo": False})
    st.subheader("B · Độ nhạy với VP của cử tri Snapshot")
    if meta:
        fit = meta["tail_fit"]
        cols = st.columns(4)
        cols[0].metric("Cử tri quan sát", meta["positive_unique_voters"])
        cols[1].metric("Chỉ số đuôi (alpha-hat)", f"{fit['alpha_hat']:.3f}" if "alpha_hat" in fit else "NA")
        cols[2].metric("Khoảng 95%", (f"{fit['alpha_ci95_low']:.3f}–{fit['alpha_ci95_high']:.3f}"
                                         if "alpha_hat" in fit else "NA"))
        cols[3].metric("Chỉ số KS", f"{fit['ks']:.3f}" if "alpha_hat" in fit else "NA")
        st.caption(f"Nguồn: {meta['space']} · đề xuất {meta['proposal_id']}. "
                   "Ước lượng đuôi mô tả người đã bỏ phiếu, không đi vào mô hình.")
    snapshot_path = ROOT / "results" / "tables" / TABLES["04 · Độ nhạy VP Snapshot"]
    if snapshot_path.exists():
        snapshot = pd.read_csv(snapshot_path)
        matched = snapshot.loc[snapshot.comparison.eq("quadratic vs baseline")].set_index("metric")
        if {"capture_rate", "nakamoto", "gini_all", "entropy_norm"}.issubset(matched.index):
            p_capture = matched.loc["capture_rate", "holm_p"]
            p_concentration = matched.loc[["nakamoto", "gini_all", "entropy_norm"], "holm_p"].max()
            sample_label = (f"{meta['positive_unique_voters']} cử tri đã bỏ phiếu" if meta else "mẫu cử tri Snapshot")
            st.markdown(f"<div class='lab-note'><b>Ý nghĩa phát hiện:</b> Trong 10 seed dùng VP "
                        f"của {sample_label}, quy tắc căn bậc hai cải thiện Nakamoto, Gini và entropy "
                        f"so với quy tắc cơ bản (p Holm ≤ {p_concentration:.4f}), nhưng không thấy giảm "
                        f"thâu tóm hậu kỳ (p Holm = {p_capture:.3f}). "
                        "Mẫu VP này tập trung mạnh; chỉ số đuôi quan sát và alpha=1.25 của "
                        "phân phối giả lập có cách ước lượng khác nhau. Không thể quy kết chênh lệch "
                        "kết quả chỉ do trọng số.</div>", unsafe_allow_html=True)
    render_research_table("04 · Độ nhạy VP Snapshot")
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
    phase6_research_section()


def compact_evidence_table(frame: pd.DataFrame, numeric_columns: tuple[str, ...]) -> None:
    """Fit a small evidence table in the research tab without hiding key columns."""
    headers = "".join(f"<th scope='col'>{escape(str(name))}</th>" for name in frame.columns)
    body = []
    for row in frame.itertuples(index=False, name=None):
        cells = []
        for name, value in zip(frame.columns, row):
            if name in numeric_columns:
                cells.append(f"<td class='lab-num'>{float(value):.4f}</td>")
            else:
                cells.append(f"<td>{escape(str(value))}</td>")
        body.append("<tr>" + "".join(cells) + "</tr>")
    st.markdown("<div class='lab-table-wrap'><table class='lab-evidence-table'><thead><tr>" +
                headers + "</tr></thead><tbody>" + "".join(body) + "</tbody></table></div>",
                unsafe_allow_html=True)


def phase6_research_section() -> None:
    """Present locked Phase-6 evidence without recomputing simulations or statistics."""
    st.subheader("C · Đối chứng cơ chế và ranh giới tách rời")
    st.caption("Chỉ đọc các kết quả Giai đoạn 6 đã lưu. Mỗi trị trung bình là trên seed ghép cặp; "
               "vòng trong cùng seed không phải quan sát độc lập.")
    tables = ROOT / "results" / "tables"
    figures = ROOT / "results" / "figures"
    path05 = tables / "table05_mechanism_ablation.csv"
    path06 = tables / "table06_decoupling_boundary.csv"
    fig08 = figures / "fig08_mechanism_ablation_routing.png"
    fig09 = figures / "fig09_decoupling_boundary.png"
    report = ROOT / "REPORT.md"
    missing = [path.name for path in (path05, path06, fig08, fig09, report) if not path.is_file()]
    if missing:
        st.error("Thiếu hiện vật nghiên cứu: " + ", ".join(missing))
        return

    st.markdown("#### 6A · Quy tắc ủy quyền và tuyến quyền phiếu")
    regime_col, window_col = st.columns(2)
    regime = regime_col.selectbox("Trạng thái đầu GĐ 6A", list(INITIAL_REGIMES),
                                  format_func=lambda x: REGIME_NAMES[x], index=1,
                                  key="phase6_regime")
    window = window_col.selectbox("Cửa sổ quan sát", ("round0", "early", "tail"),
                                  format_func=lambda x: {"round0": "Vòng 0 · trước Fermi",
                                                         "early": "Vòng 0–49 · diễn biến sớm",
                                                         "tail": "Vòng 800–999 · hậu kỳ"}[x],
                                  index=1, key="phase6_window")
    data05 = pd.read_csv(path05)
    metrics05 = ("V_tot_share", "stuck_share", "captured")
    current = data05.loc[data05.regime.eq(regime) & data05.window.eq(window)]
    summary = current.loc[current.section.eq("summary") & current.metric.isin(metrics05),
                          ["scenario", "metric", "mean"]]
    summary = summary.pivot(index="scenario", columns="metric", values="mean")
    summary = summary.reindex(PHASE6_RULE_NAMES).rename(index=PHASE6_RULE_NAMES,
                                                        columns=PHASE6_METRIC_NAMES).reset_index()
    summary = summary.rename(columns={"scenario": "Quy tắc"})
    compact_evidence_table(summary, tuple(name for name in summary.columns if name != "Quy tắc"))
    reroute = current.loc[current.section.eq("summary") & current.scenario.eq("cap_depth") &
                          current.metric.eq("d_rerouted_to_c_share"), "mean"]
    st.caption("Các cột VP là tỷ trọng trên tổng VP; thâu tóm là trung bình theo vòng. "
               f"Cap + Depth chuyển D qua ứng viên dự phòng tới C: {float(reroute.iloc[0]):.2%} "
               "tổng VP trong cửa sổ này.")
    comparison = current.loc[current.section.eq("paired_test") &
                             current.comparison.str.endswith("vs baseline", na=False) &
                             current.metric.isin(("V_tot_share", "stuck_share",
                                                  "d_rerouted_to_c_share", "captured")),
                             ["scenario", "metric", "mean", "p_holm"]].copy()
    comparison["scenario"] = comparison["scenario"].map(PHASE6_RULE_NAMES)
    comparison["metric"] = comparison["metric"].map(PHASE6_METRIC_NAMES)
    comparison = comparison.rename(columns={"scenario": "Quy tắc so với cơ bản", "metric": "Chỉ số",
                                            "mean": "Chênh lệch TB", "p_holm": "p Holm"})
    with st.expander("Xem kiểm định ghép cặp với quy tắc cơ bản"):
        st.dataframe(comparison, width="stretch", hide_index=True, height=300,
                     column_config={"Quy tắc so với cơ bản": st.column_config.TextColumn(
                                        "Quy tắc so với cơ bản", width="medium"),
                                    "Chỉ số": st.column_config.TextColumn("Chỉ số", width="medium"),
                                    **{name: st.column_config.NumberColumn(name, format="%.4f",
                                                                           width="small")
                                       for name in ("Chênh lệch TB", "p Holm")}})
        st.caption("Holm theo 26 chỉ số trong mỗi trạng thái đầu × cửa sổ × so sánh. "
                   "Chênh lệch định tuyến không tự chứng minh nguyên nhân thâu tóm.")
    st.image(str(fig08), caption="Hình 08 · định tuyến và phiếu kẹt", width=760)
    dl05, dl08 = st.columns(2)
    dl05.download_button("Tải Bảng 05 · CSV", path05.read_bytes(), file_name=path05.name,
                         mime="text/csv", key="phase6_table05_download")
    dl08.download_button("Tải Hình 08 · PNG", fig08.read_bytes(), file_name=fig08.name,
                         mime="image/png", key="phase6_fig08_download")

    st.markdown("#### 6B · Bốn mức bất bình đẳng quyền phiếu")
    data06 = pd.read_csv(path06)
    selected_metric = st.selectbox("Chỉ số GĐ 6B", ("captured", "nakamoto", "gini_all",
                                                 "shannon_entropy_norm"),
                                   format_func=lambda x: PHASE6_METRIC_NAMES[x],
                                   key="phase6_boundary_metric")
    display06 = data06.loc[data06.metric.eq(selected_metric),
                           ["level", "baseline_mean", "quadratic_mean",
                            "mean_paired_delta", "p_holm"]].copy()
    display06["level"] = display06["level"].replace({"pareto_2.00": "Pareto 2,00",
                                                       "pareto_1.25": "Pareto 1,25",
                                                       "pareto_0.80": "Pareto 0,80",
                                                       "snapshot_arbitrum": "VP Snapshot"})
    display06 = display06.rename(columns={"level": "Mức",
                                          "baseline_mean": "Cơ bản", "quadratic_mean": "Căn bậc hai",
                                          "mean_paired_delta": "Chênh lệch TB", "p_holm": "p Holm"})
    compact_evidence_table(display06, ("Cơ bản", "Căn bậc hai", "Chênh lệch TB", "p Holm"))
    st.markdown('<div class="lab-note"><b>Giới hạn suy luận:</b> Bảng 06 hiệu chỉnh Holm bốn chỉ số '
                'trong từng mức. Nếu gộp 16 phép thử ở cả bốn mức, p điều chỉnh của thâu tóm tại '
                'Pareto 0,80 là 0,28125 thay vì 0,03125. Ở mẫu VP Snapshot, thâu tóm bằng 1,000 '
                'ở cả hai luật trong 10 seed; đây là trần quan sát, không chứng minh hai luật tương đương. '
                'Bốn điểm không xác định ngưỡng liên tục.</div>', unsafe_allow_html=True)
    st.image(str(fig09), caption="Hình 09 · chỉ số phân bổ và thâu tóm", width=760)
    dl06, dl09, dl_report = st.columns(3)
    dl06.download_button("Tải Bảng 06 · CSV", path06.read_bytes(), file_name=path06.name,
                         mime="text/csv", key="phase6_table06_download")
    dl09.download_button("Tải Hình 09 · PNG", fig09.read_bytes(), file_name=fig09.name,
                         mime="image/png", key="phase6_fig09_download")
    dl_report.download_button("Tải báo cáo · Markdown", report.read_bytes(), file_name=report.name,
                              mime="text/markdown", key="phase6_report_download")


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
        if "Chỉ số" in display:
            display["Chỉ số"] = display["Chỉ số"].map(METRIC_NAMES)
        if "So sánh" in display:
            display["So sánh"] = display["So sánh"].replace({
                "quadratic vs baseline": "Căn bậc hai / cơ bản",
                "cap_depth vs baseline": "Giới hạn + độ sâu / cơ bản",
            })
        formatted = display.style
        if "Ý nghĩa 5%" in display:
            formatted = formatted.map(
                lambda value: "background-color:#DCFCE7;color:#14532D;font-weight:700"
                if value == "Có" else "", subset=["Ý nghĩa 5%"])
        st.dataframe(formatted, width="stretch", hide_index=True, height=320,
                     column_config={name: st.column_config.NumberColumn(name, format="%.4f")
                                    for name in ("Chênh lệch TB", "p Holm") if name in display})
        with st.expander("Xem tất cả cột dữ liệu gốc"):
            selected_columns = st.multiselect("Chọn cột muốn xem", list(frame.columns),
                                               default=list(frame.columns[:6]),
                                               key=f"raw_columns_{table_path.stem}")
            if selected_columns:
                st.dataframe(frame[selected_columns], width="stretch", hide_index=True,
                             height=320)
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
    tabs = st.tabs(["ODE và tam giác", "Mạng ủy quyền", "Mô phỏng sống", "Kết quả nghiên cứu"],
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

