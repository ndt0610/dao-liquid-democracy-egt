"""Phase-1 simplex figures from the analytical ODE."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .math_model import ModelParams, find_equilibria_and_stability, integrate_trajectory, replicator_rhs


HEIGHT = np.sqrt(3) / 2
HIGHLIGHT_STARTS = (
    (0.70, 0.20, 0.10),
    (0.25, 0.55, 0.20),
    (0.30, 0.40, 0.30),
)


def _xy(states: np.ndarray) -> np.ndarray:
    states = np.asarray(states)
    return np.column_stack((states[..., 1] + 0.5 * states[..., 2], HEIGHT * states[..., 2]))


def _frame(ax: plt.Axes) -> None:
    ax.plot([0, 1, 0.5, 0], [0, 0, HEIGHT, 0], color="#263238", lw=1.3)
    for label, xy in (("A", (0, -0.055)), ("D", (1, -0.055)), ("C", (0.5, HEIGHT + 0.045))):
        ax.text(*xy, label, ha="center", va="center", weight="bold", fontsize=12)
    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.10, HEIGHT + 0.10)
    ax.set_aspect("equal")
    ax.axis("off")


def _field(ax: plt.Axes, p: ModelParams) -> None:
    points, directions = [], []
    for ai in range(1, 15):
        for ci in range(1, 15 - ai):
            a, c = ai / 15, ci / 15
            d = 1 - a - c
            x = np.array([a, d, c])
            rhs = replicator_rhs(0, x, p)
            points.append(_xy(x[None, :])[0])
            directions.append(_xy(rhs[None, :])[0])
    points = np.asarray(points)
    directions = np.asarray(directions)
    sizes = np.linalg.norm(directions, axis=1)
    directions = directions / np.maximum(sizes[:, None], 1e-15) * 0.025
    ax.quiver(points[:, 0], points[:, 1], directions[:, 0], directions[:, 1],
              angles="xy", scale_units="xy", scale=1, color="#82939a",
              alpha=0.63, width=0.0023, headwidth=3)


def _equilibria(ax: plt.Axes, p: ModelParams, legend: bool) -> None:
    styles = {
        "ESS": dict(marker="o", facecolor="#178354", edgecolor="white", s=70, zorder=6),
        "LASE": dict(marker="o", facecolor="#3f86a8", edgecolor="white", s=70, zorder=6),
        "unstable": dict(marker="x", color="#bb4938", s=68, linewidths=1.7, zorder=6),
        "unresolved": dict(marker="s", facecolor="#a67733", edgecolor="white", s=58, zorder=6),
    }
    seen = set()
    for eq in find_equilibria_and_stability(p):
        tag = "ESS" if eq.is_ess else "LASE" if eq.is_lase else (
            "unstable" if eq.stability == "unstable_or_saddle" else "unresolved")
        xy = _xy(eq.state[None, :])[0]
        ax.scatter(*xy, label=tag if legend and tag not in seen else None, **styles[tag])
        seen.add(tag)


def plot_simplex(ax: plt.Axes, p: ModelParams, title: str, legend: bool = False) -> None:
    _frame(ax)
    _field(ax, p)
    for initial, color in zip(HIGHLIGHT_STARTS, ("#2767a9", "#ce7a24", "#9b4aa1")):
        _, states = integrate_trajectory(initial, p, t_end=120, num_points=350)
        xy = _xy(states)
        ax.plot(xy[:, 0], xy[:, 1], lw=1.7, color=color, alpha=0.85)
        ax.scatter(*xy[0], s=18, color=color, zorder=5)
    _equilibria(ax, p, legend)
    ax.set_title(title, fontsize=11, pad=9)
    if legend:
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.075), ncol=3,
                  frameon=False, fontsize=8)


def save_phase_figures(directory: str | Path, p: ModelParams = ModelParams()) -> tuple[Path, Path]:
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    first = directory / "fig01_simplex_default.png"
    second = directory / "fig02_simplex_sweep_alpha.png"

    fig, ax = plt.subplots(figsize=(8, 7))
    plot_simplex(ax, p, "Default parameters: three-strategy replicator dynamics", legend=True)
    fig.text(0.5, 0.03, "Green: numerical ESS probe   |   Red: unstable / saddle", ha="center", fontsize=8)
    fig.savefig(first, dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5.2))
    for ax, alpha in zip(axes, (0.5, 1.5, 2.5)):
        plot_simplex(ax, replace(p, alpha=alpha), rf"Delegation attraction $\alpha={alpha}$")
    fig.suptitle("Effect of colluder delegation attraction on the phase portrait", fontsize=13)
    fig.savefig(second, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return first, second


def estimate_capture_basin(p: ModelParams, resolution: int = 12) -> tuple[int, int, float]:
    """Count grid starts whose trajectory ends near the colluder vertex.

    This finite-time grid estimate is descriptive; it is not a basin proof.
    """
    captured = total = 0
    for a in range(1, resolution):
        for c in range(1, resolution - a):
            initial = (a / resolution, 1 - (a + c) / resolution, c / resolution)
            _, states = integrate_trajectory(initial, p, t_end=120, num_points=2)
            captured += bool(states[-1, 2] > 0.9)
            total += 1
    return captured, total, captured / total
