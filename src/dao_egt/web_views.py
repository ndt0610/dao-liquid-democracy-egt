"""Matplotlib views for the local research dashboard."""

from __future__ import annotations

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd

from .delegation_graph import A, C, D, DelegationResult, TrustNetwork

PALETTE = {A: "#0072B2", D: "#D55E00", C: "#CC79A7"}
SCENARIO_PALETTE = {"baseline": "#0072B2", "cap_depth": "#D55E00", "quadratic": "#009E73"}


def delegation_figure(network: TrustNetwork, strategies: np.ndarray,
                      result: DelegationResult, seed: int, selected: int | None = None):
    """Render a small trust network and the directed edges actually selected by D."""
    graph = nx.Graph()
    graph.add_nodes_from(range(network.n))
    for u in range(network.n):
        graph.add_edges_from((u, int(v)) for v in network.neighbors(u) if u < v)
    pos = nx.spring_layout(graph, seed=seed, iterations=65)
    fig, ax = plt.subplots(figsize=(10.5, 8.0), dpi=120)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    nx.draw_networkx_edges(graph, pos, ax=ax, edge_color="#CBD5E1", width=0.65, alpha=0.34)
    delegation_edges = [(u, int(v)) for u, v in enumerate(result.delegate) if v >= 0]
    nx.draw_networkx_edges(graph, pos, edgelist=delegation_edges, ax=ax, edge_color="#334155",
                           width=1.55, alpha=0.85, arrows=True, arrowsize=14,
                           arrowstyle="-|>", node_size=100, connectionstyle="arc3,rad=0.07")
    if selected is not None and 0 <= selected < network.n:
        route = delegation_path(result, selected)
        route_edges = list(zip(route, route[1:]))
        if route_edges:
            nx.draw_networkx_edges(graph, pos, edgelist=route_edges, ax=ax,
                                   edge_color="#6D28D9", width=3.2, alpha=1,
                                   arrows=True, arrowsize=20, arrowstyle="-|>",
                                   node_size=100, connectionstyle="arc3,rad=0.07")
    weights = network.token_weights
    median_weight = max(float(np.median(weights)), 1e-12)
    sizes = (80 + 480 * np.log1p(weights / median_weight) /
             max(float(np.log1p(np.max(weights) / median_weight)), 1))
    for strategy in (A, D, C):
        nodes = np.flatnonzero(strategies == strategy)
        nx.draw_networkx_nodes(graph, pos, nodelist=nodes.tolist(), node_size=sizes[nodes],
                               node_color=PALETTE[strategy], edgecolors="#FFFFFF",
                               linewidths=0.8, ax=ax, label={A: "A · Active", D: "D · Delegating", C: "C · Colluding"}[strategy])
    stuck = np.flatnonzero(result.root == -1)
    if len(stuck):
        nx.draw_networkx_nodes(graph, pos, nodelist=stuck.tolist(), node_size=sizes[stuck] + 40,
                               node_color="none", edgecolors="#0F172A", linewidths=1.35, ax=ax,
                               label="Unresolved / stuck")
    if selected is not None and 0 <= selected < network.n:
        nx.draw_networkx_nodes(graph, pos, nodelist=[selected], node_size=[sizes[selected] + 110],
                               node_color="none", edgecolors="#6D28D9", linewidths=2.8, ax=ax,
                               label="Selected wallet")
        ax.annotate(str(selected), pos[selected], xytext=(8, 8), textcoords="offset points",
                    fontsize=10, fontweight="bold", color="#0F172A")
    ax.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0",
              fontsize=9, ncol=2)
    ax.set_title("Trust network and one-round delegation", loc="left", fontsize=15,
                 fontweight="bold", color="#0F172A", pad=14)
    ax.axis("off")
    fig.tight_layout()
    return fig


def delegation_path(result: DelegationResult, start: int) -> list[int]:
    """Follow selected delegation pointers until a voter, abstention, or cycle."""
    if not 0 <= start < len(result.delegate):
        raise ValueError("Selected node outside the network")
    path = [start]
    seen = {start}
    current = start
    while result.delegate[current] >= 0:
        current = int(result.delegate[current])
        path.append(current)
        if current in seen:
            break
        seen.add(current)
    return path


def trajectory_figure(records: dict[str, pd.DataFrame]):
    """Compare A/D/C evolution, concentration, and capture across scenarios."""
    fig = plt.figure(figsize=(12, 6.4), dpi=120)
    grid = fig.add_gridspec(2, 2, width_ratios=[1.18, 1], hspace=0.35, wspace=0.24)
    axes = [fig.add_subplot(grid[:, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, 1])]
    fig.patch.set_facecolor("#FFFFFF")
    for scenario, frame in records.items():
        color = SCENARIO_PALETTE[scenario]
        name = {"baseline": "Baseline", "cap_depth": "Cap + Depth", "quadratic": "Quadratic"}[scenario]
        line_style = "--" if scenario == "cap_depth" else ":" if scenario == "quadratic" else "-"
        axes[0].plot(frame["round"], frame.x_A_count, color=color, linewidth=1.8, label=f"{name} · A")
        axes[0].plot(frame["round"], frame.x_C_count, color=color, linewidth=1.1, linestyle="--", alpha=0.8,
                     label=f"{name} · C")
        axes[1].plot(frame["round"], frame.nakamoto, color=color, linewidth=1.6,
                     linestyle=line_style, label=name)
        axes[2].plot(frame["round"], frame.captured.rolling(25, min_periods=1).mean(),
                     color=color, linewidth=1.8, linestyle=line_style, label=name)
    for ax in axes:
        ax.grid(color="#E2E8F0", linewidth=0.7, alpha=0.8)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(colors="#475569")
        ax.legend(loc="upper right", ncol=3, frameon=False, fontsize=8)
    axes[0].set_ylabel("Population share")
    axes[1].set_ylabel("Nakamoto")
    axes[2].set_ylabel("Capture · 25-round mean")
    axes[0].set_xlabel("Round")
    axes[1].set_xlabel("Round")
    axes[2].set_xlabel("Round")
    axes[0].set_ylim(0, 1)
    axes[2].set_ylim(-0.06, 1.08)
    fig.suptitle("Paired scenario trajectories", x=0.08, ha="left", fontsize=15,
                 fontweight="bold", color="#0F172A")
    fig.subplots_adjust(top=0.88, bottom=0.10, left=0.08, right=0.98)
    return fig
