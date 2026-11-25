"""Interactive Plotly views for the local app; report PNG rendering stays separate."""

from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import plotly.graph_objects as go

from dao_egt.delegation_graph import A, C, D, DelegationResult, TrustNetwork
from dao_egt.math_model import Equilibrium, ModelParams, integrate_trajectory, replicator_rhs
from dao_egt.plotting import HIGHLIGHT_STARTS
from dao_egt.web_views import delegation_path

HEIGHT = np.sqrt(3) / 2
COLORS = {"baseline": "#0072B2", "cap_depth": "#D55E00", "quadratic": "#009E73"}
RULES = {"baseline": "Cơ bản", "cap_depth": "Giới hạn + độ sâu", "quadratic": "Căn bậc hai"}
GROUPS = {A: "A · Tự bỏ phiếu", D: "D · Ủy quyền", C: "C · Thông đồng"}
GROUP_COLORS = {A: "#0072B2", D: "#D55E00", C: "#CC79A7"}


def _simplex_xy(states: np.ndarray) -> np.ndarray:
    states = np.asarray(states)
    return np.column_stack((states[..., 1] + 0.5 * states[..., 2], HEIGHT * states[..., 2]))


def simplex_figure(params: ModelParams, equilibria: list[Equilibrium],
                   custom_start: tuple[float, float, float]) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=[0, 1, 0.5, 0], y=[0, 0, HEIGHT, 0], mode="lines",
                             line=dict(color="#263238", width=2), name="Biên tam giác",
                             hoverinfo="skip", showlegend=False))
    for ai in range(1, 11):
        for ci in range(1, 11 - ai):
            a, c = ai / 11, ci / 11
            state = np.array([a, 1 - a - c, c])
            direction = _simplex_xy(replicator_rhs(0, state, params)[None, :])[0]
            norm = np.linalg.norm(direction)
            if norm <= 1e-12:
                continue
            start = _simplex_xy(state[None, :])[0]
            end = start + direction / norm * 0.022
            fig.add_annotation(x=end[0], y=end[1], ax=start[0], ay=start[1],
                               xref="x", yref="y", axref="x", ayref="y",
                               showarrow=True, arrowhead=2, arrowsize=0.8, arrowwidth=1,
                               arrowcolor="#A5B4BA")
    fig.add_trace(go.Scatter(x=[None], y=[None], mode="lines", name="Hướng thay đổi",
                             line=dict(color="#A5B4BA", width=2), hoverinfo="skip"))
    starts = [*HIGHLIGHT_STARTS, custom_start]
    for index, (initial, color) in enumerate(zip(
            starts, ("#2767A9", "#CE7A24", "#9B4AA1", "#6D28D9"))):
        _, states = integrate_trajectory(initial, params, t_end=120, num_points=350)
        xy = _simplex_xy(states)
        label = (f"Điểm tự chọn A/D/C={initial[0]:.2f}/{initial[1]:.2f}/{initial[2]:.2f}"
                 if index == 3 else f"Mẫu {index + 1} · A/D/C={initial[0]:.2f}/{initial[1]:.2f}/{initial[2]:.2f}")
        fig.add_trace(go.Scatter(x=xy[:, 0], y=xy[:, 1], mode="lines+markers", name=label,
                                 line=dict(color=color, width=3 if index == 3 else 2),
                                 marker=dict(size=[8] + [0] * (len(xy) - 1)),
                                 customdata=states,
                                 hovertemplate="A %{customdata[0]:.1%}<br>D %{customdata[1]:.1%}"
                                               "<br>C %{customdata[2]:.1%}<extra>%{fullData.name}</extra>"))
    for tag, condition, color, symbol in (
            ("ESS số", lambda e: e.is_ess, "#178354", "circle"),
            ("LASE", lambda e: e.is_lase and not e.is_ess, "#3F86A8", "circle"),
            ("Không ổn định", lambda e: e.stability == "unstable_or_saddle", "#BB4938", "x"),
            ("Chưa kết luận", lambda e: not e.is_lase and e.stability != "unstable_or_saddle",
             "#A67733", "square")):
        selected = [e for e in equilibria if condition(e)]
        if not selected:
            continue
        xy = _simplex_xy(np.array([e.state for e in selected]))
        texts = [f"{ {'vertex':'Đỉnh','edge':'Cạnh','interior':'Nội miền'}[e.kind] }"
                 f"<br>A {e.x_A:.3f} · D {e.x_D:.3f} · C {e.x_C:.3f}"
                 f"<br>LASE: {'Có' if e.is_lase else 'Không'} · ESS số: {'Có' if e.is_ess else 'Không'}"
                 f"<br>Sai số dư: {e.residual:.1e}" for e in selected]
        fig.add_trace(go.Scatter(x=xy[:, 0], y=xy[:, 1], mode="markers", name=tag,
                                 marker=dict(size=13, color=color, symbol=symbol,
                                             line=dict(color="white", width=1)),
                                 text=texts, hovertemplate="%{text}<extra></extra>"))
    for label, x, y in (("A", 0, -0.045), ("D", 1, -0.045), ("C", 0.5, HEIGHT + 0.045)):
        fig.add_annotation(x=x, y=y, text=f"<b>{label}</b>", showarrow=False,
                           font=dict(size=17, color="#0F172A"))
    fig.update_layout(height=570, margin=dict(l=12, r=12, t=95, b=25),
                      legend=dict(orientation="h", y=1.16, x=0, font=dict(size=10)),
                      xaxis=dict(range=[-0.08, 1.08], visible=False, scaleanchor="y"),
                      yaxis=dict(range=[-0.09, HEIGHT + 0.09], visible=False),
                      plot_bgcolor="white", paper_bgcolor="white", dragmode="zoom")
    return fig


def network_figure(network: TrustNetwork, strategies: np.ndarray, result: DelegationResult,
                   seed: int, selected: int) -> go.Figure:
    graph = nx.Graph()
    graph.add_nodes_from(range(network.n))
    for u in range(network.n):
        graph.add_edges_from((u, int(v)) for v in network.neighbors(u) if u < v)
    pos = nx.spring_layout(graph, seed=seed, iterations=65)
    fig = go.Figure()
    trust_x, trust_y = [], []
    for u, v in graph.edges():
        trust_x.extend((pos[u][0], pos[v][0], None))
        trust_y.extend((pos[u][1], pos[v][1], None))
    fig.add_trace(go.Scatter(x=trust_x, y=trust_y, mode="lines", name="Quan hệ tin cậy",
                             line=dict(color="#D5DEE8", width=1), opacity=0.6,
                             hoverinfo="skip", showlegend=False))
    route = delegation_path(result, selected)
    route_edges = set(zip(route, route[1:]))
    for u, v in enumerate(result.delegate):
        if v < 0:
            continue
        v = int(v)
        highlight = (u, v) in route_edges
        fig.add_annotation(x=pos[v][0], y=pos[v][1], ax=pos[u][0], ay=pos[u][1],
                           xref="x", yref="y", axref="x", ayref="y", showarrow=True,
                           arrowhead=2, arrowsize=1, arrowwidth=3 if highlight else 1.3,
                           arrowcolor="#6D28D9" if highlight else "#475569", opacity=0.9)
    for strategy in (A, D, C):
        nodes = np.flatnonzero(strategies == strategy)
        median = max(float(np.median(network.token_weights)), 1e-12)
        sizes = 13 + 23 * np.log1p(network.token_weights[nodes] / median) / max(
            np.log1p(np.max(network.token_weights) / median), 1)
        details = []
        for node in nodes:
            path = " → ".join(map(str, delegation_path(result, int(node))))
            root = "Chưa phân giải" if result.root[node] < 0 else f"Ví {result.root[node]}"
            depth = "—" if result.depth[node] < 0 else str(result.depth[node])
            details.append(f"<b>Ví #{node}</b> · {GROUPS[strategy]}"
                           f"<br>Token {network.token_weights[node]:.3%}"
                           f"<br>Phiếu hiệu dụng {result.vp_eff[node] / result.total_vote_weight:.3%}"
                           f"<br>Tuyến: {path}<br>Đại biểu cuối: {root} · Độ sâu: {depth}")
        fig.add_trace(go.Scatter(x=[pos[i][0] for i in nodes], y=[pos[i][1] for i in nodes],
                                 mode="markers", name=GROUPS[strategy], customdata=nodes,
                                 text=details, hovertemplate="%{text}<extra></extra>",
                                 marker=dict(size=sizes, color=GROUP_COLORS[strategy],
                                             line=dict(width=[3 if i == selected else 1 for i in nodes],
                                                       color=["#6D28D9" if i == selected else "white"
                                                              for i in nodes]))))
    fig.update_layout(height=580, margin=dict(l=5, r=5, t=55, b=5),
                      legend=dict(orientation="h", y=1.08, x=0),
                      xaxis=dict(visible=False), yaxis=dict(visible=False, scaleanchor="x"),
                      plot_bgcolor="white", paper_bgcolor="white", dragmode="pan")
    return fig


def live_figures(records: dict[str, pd.DataFrame]) -> list[go.Figure]:
    figures = [go.Figure(), go.Figure(), go.Figure()]
    for scenario, frame in records.items():
        color = COLORS[scenario]
        rule = RULES[scenario]
        for group, field, dash in (("A", "x_A_count", "solid"),
                                   ("D", "x_D_count", "dash"),
                                   ("C", "x_C_count", "dot")):
            figures[0].add_trace(go.Scatter(x=frame["round"], y=frame[field], mode="lines",
                                            name=rule if group == "A" else f"{rule} · {group}",
                                            legendgroup=scenario, showlegend=group == "A",
                                            line=dict(color=color, width=2, dash=dash),
                                            hovertemplate="Vòng %{x}<br>Tỷ lệ %{y:.1%}<extra>%{fullData.name}</extra>"))
        figures[1].add_trace(go.Scatter(x=frame["round"], y=frame.nakamoto, mode="lines",
                                        name=rule, line=dict(color=color, width=2),
                                        hovertemplate="Vòng %{x}<br>Nakamoto %{y:.1f}<extra>%{fullData.name}</extra>"))
        figures[2].add_trace(go.Scatter(x=frame["round"],
                                        y=frame.captured.rolling(25, min_periods=1).mean(),
                                        mode="lines", name=rule, line=dict(color=color, width=2),
                                        hovertemplate="Vòng %{x}<br>Trung bình 25 vòng %{y:.1%}"
                                                      "<extra>%{fullData.name}</extra>"))
    for fig, title, percent in zip(figures,
                                   ("Tỷ lệ A / D / C", "Mức tập trung Nakamoto",
                                    "Tần suất thâu tóm · trung bình 25 vòng"),
                                   (True, False, True)):
        fig.update_layout(title=title, height=350, margin=dict(l=25, r=10, t=105, b=45),
                          legend=dict(orientation="h", y=1.27, x=0, font=dict(size=10),
                                      groupclick="togglegroup"),
                          hovermode="x unified", plot_bgcolor="white", paper_bgcolor="white",
                          xaxis_title="Vòng", yaxis_title="Tỷ lệ" if percent else "Số đại biểu")
        fig.update_yaxes(tickformat=".0%" if percent else None, range=[-0.06, 1.06] if percent else None,
                         gridcolor="#E2E8F0")
    return figures


def round_bars(records: dict[str, pd.DataFrame], t: int) -> tuple[go.Figure, go.Figure]:
    rows = [(RULES[scenario], frame.iloc[t]) for scenario, frame in records.items()]
    figures = []
    for columns, title in ((("v_A_share", "v_C_share", "stuck_share"), "Quyền phiếu tại vòng"),
                           (("x_A_count", "x_D_count", "x_C_count"), "Tỷ lệ cử tri tại vòng")):
        fig = go.Figure()
        for field, label, color in zip(columns, ("Phe A", "Phe C", "Chưa phân giải")
                                       if columns[0] == "v_A_share" else ("Nhóm A", "Nhóm D", "Nhóm C"),
                                       ("#0072B2", "#CC79A7", "#94A3B8")
                                       if columns[0] == "v_A_share" else ("#0072B2", "#D55E00", "#CC79A7")):
            fig.add_trace(go.Bar(x=[name for name, _ in rows], y=[float(row[field]) for _, row in rows],
                                 name=label, marker_color=color,
                                 hovertemplate="%{x}<br>%{fullData.name}: %{y:.1%}<extra></extra>"))
        fig.update_layout(title=f"{title} {t}", barmode="stack", height=280,
                          margin=dict(l=20, r=10, t=45, b=35),
                          legend=dict(orientation="h", y=1.15, x=0),
                          yaxis=dict(tickformat=".0%", range=[0, 1.05], gridcolor="#E2E8F0"),
                          plot_bgcolor="white", paper_bgcolor="white")
        figures.append(fig)
    return figures[0], figures[1]


def paired_seeds_figure(frame: pd.DataFrame, regime: str, metric: str) -> go.Figure:
    subset = frame.loc[(frame.experiment == "main") & (frame.N == 500) &
                       (frame.init_regime == regime)]
    fig = go.Figure()
    for scenario in ("baseline", "cap_depth", "quadratic"):
        rows = subset.loc[subset.scenario == scenario].sort_values("seed")
        fig.add_trace(go.Scatter(x=rows.seed, y=rows[metric], mode="lines+markers",
                                 name=RULES[scenario], line=dict(color=COLORS[scenario], width=1.5),
                                 marker=dict(size=8),
                                 hovertemplate="Seed %{x}<br>Giá trị %{y:.3f}"
                                               "<extra>%{fullData.name}</extra>"))
    fig.update_layout(height=360, margin=dict(l=20, r=10, t=80, b=45),
                      legend=dict(orientation="h", y=1.20, x=0),
                      xaxis_title="Seed ghép cặp", yaxis_title="Giá trị", hovermode="x unified",
                      plot_bgcolor="white", paper_bgcolor="white")
    if metric == "tail_capture_rate":
        fig.update_yaxes(tickformat=".0%", range=[-0.03, 1.03])
    return fig
