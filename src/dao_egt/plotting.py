"""Phase-1 simplex figures from the analytical ODE."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd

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
        handles = [
            Line2D([], [], marker="o", linestyle="none", markerfacecolor="#178354",
                   markeredgecolor="white", markersize=9, label="ESS probe (if present)"),
            Line2D([], [], marker="o", linestyle="none", markerfacecolor="#3f86a8",
                   markeredgecolor="white", markersize=9, label="LASE (if present)"),
            Line2D([], [], marker="x", linestyle="none", color="#bb4938",
                   markersize=9, label="Unstable / saddle"),
            Line2D([], [], color="#82939a", linewidth=1.5, label="Direction field"),
        ]
        for initial, color in zip(HIGHLIGHT_STARTS, ("#2767a9", "#ce7a24", "#9b4aa1")):
            handles.append(Line2D([], [], color=color, linewidth=2,
                                  label=f"Start A/D/C={initial[0]:.2f}/{initial[1]:.2f}/{initial[2]:.2f}"))
        ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.06),
                  ncol=2, frameon=False, fontsize=7.5)


def save_phase_figures(directory: str | Path, p: ModelParams = ModelParams()) -> tuple[Path, Path]:
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    first = directory / "fig01_simplex_default.png"
    second = directory / "fig02_simplex_sweep_alpha.png"

    fig, ax = plt.subplots(figsize=(8, 7))
    plot_simplex(ax, p, "Default parameters: three-strategy replicator dynamics", legend=True)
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


# Okabe-Ito colors for Phase-4 figures.
STRATEGY_COLORS = {"A": "#0072B2", "D": "#E69F00", "C": "#D55E00"}
SCENARIO_COLORS = {"baseline": "#0072B2", "cap_depth": "#D55E00", "quadratic": "#009E73"}
SCENARIO_LABELS = {"baseline": "Baseline", "cap_depth": "Cap + Depth", "quadratic": "Quadratic"}
SCENARIOS = ("baseline", "cap_depth", "quadratic")


def _publication_style() -> None:
    plt.rcParams.update({
        "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
        "legend.fontsize": 8, "figure.titlesize": 12,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": "#d9d9d9", "grid.alpha": 0.45,
        "grid.linewidth": 0.6,
    })


def _save(fig: plt.Figure, path: Path) -> None:
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _round_band(ax: plt.Axes, frame: pd.DataFrame, field: str, color: str,
                label: str, limit: int | None = None, alpha: float = 0.18) -> None:
    if limit is not None:
        frame = frame[frame["round"] < limit]
    quantiles = frame.groupby("round")[field].quantile([0.25, 0.5, 0.75]).unstack()
    x = quantiles.index.to_numpy(dtype=float)
    ax.fill_between(x, quantiles[0.25].to_numpy(), quantiles[0.75].to_numpy(),
                    color=color, alpha=alpha, linewidth=0)
    ax.plot(x, quantiles[0.5].to_numpy(), color=color, lw=1.8, label=label)


def _figure03(raw: Path, figures: Path) -> Path:
    basin = pd.read_csv(raw / "analytical_basin_estimates.csv")
    fig, axes = plt.subplots(1, 3, figsize=(12.4, 3.7), sharey=True)
    symbols = {"c_v": r"Voting cost $c_v$", "alpha": r"Colluder attraction $\alpha$", "R": r"Private reward $R$"}
    for ax, parameter in zip(axes, ("c_v", "alpha", "R")):
        subset = basin[basin.sweep_parameter == parameter].sort_values("sweep_value")
        ax.plot(subset.sweep_value, subset.capture_basin_grid_fraction,
                color=SCENARIO_COLORS["quadratic"], marker="o", lw=2, ms=5)
        ax.set_title(symbols[parameter])
        ax.set_xlabel("Parameter value")
        ax.set_ylim(0, 1.05)
        if parameter == "c_v":
            threshold = 0.05 + 0.60
            ax.axvline(threshold, color=SCENARIO_COLORS["cap_depth"], ls="--", lw=1.5)
            ax.text(threshold - 0.015, 0.11, r"$c_d+l_d=0.65$", rotation=90,
                    color=SCENARIO_COLORS["cap_depth"], ha="right", va="bottom", fontsize=8)
    axes[0].set_ylabel("Fraction of 55 starts converging to C")
    fig.suptitle("ODE sensitivity · finite grid of 55 interior starts · horizon t=120")
    path = figures / "fig03_ode_sensitivity_basin.png"
    _save(fig, path)
    return path


def _figure04(raw: Path, figures: Path) -> Path:
    fig, axes = plt.subplots(2, 3, figsize=(15, 7.7), sharex=True, sharey=True)
    for row, regime in enumerate(("healthy_start", "apathy_high")):
        for col, scenario in enumerate(SCENARIOS):
            ax = axes[row, col]
            frame = pd.read_csv(raw / f"phase3_main_{regime}_{scenario}.csv")
            for _, seed_frame in frame.groupby("seed"):
                ax.plot(seed_frame["round"], seed_frame["x_C_count"],
                        color=STRATEGY_COLORS["C"], alpha=0.15, lw=0.45)
            for strategy in ("A", "D", "C"):
                _round_band(ax, frame, f"x_{strategy}_count", STRATEGY_COLORS[strategy],
                            f"{strategy} median · IQR", alpha=0.14)
            ax.set_title(f"{regime.replace('_', ' ')} · {SCENARIO_LABELS[scenario]}")
            ax.set_xlim(0, 999)
            ax.set_ylim(0, 1)
            if row == 1:
                ax.set_xlabel("Voting round")
            if col == 0:
                ax.set_ylabel("Fraction of wallets")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(0.5, -0.01),
               ncol=3, frameon=False)
    fig.suptitle("Network strategy trajectories · N=500 · 20 paired seeds · median and IQR")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    path = figures / "fig04_network_trajectories_main.png"
    _save(fig, path)
    return path


def _figure05(raw: Path, figures: Path) -> Path:
    summary = pd.read_csv(raw / "phase3_seed_summary.csv")
    summary = summary[(summary.experiment == "main") & (summary.N == 500)]
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.2), sharex=True)
    rng = np.random.default_rng(3505)  # visual jitter only
    for row, regime in enumerate(("healthy_start", "apathy_high")):
        subset = summary[summary.init_regime == regime]
        for col, (field, label) in enumerate((("tail_capture_rate", "Tail capture rate"),
                                               ("tail_mean_x_A_count", "Tail active voters x_A"))):
            ax = axes[row, col]
            pivot = subset.pivot(index="seed", columns="scenario", values=field)
            for _, values in pivot.iterrows():
                ax.plot(range(3), [values[s] for s in SCENARIOS],
                        color="#7a7a7a", alpha=0.3, lw=0.8, zorder=1)
            for index, scenario in enumerate(SCENARIOS):
                values = pivot[scenario].to_numpy()
                ax.scatter(index + rng.uniform(-0.065, 0.065, len(values)), values,
                           s=23, color=SCENARIO_COLORS[scenario], alpha=0.8,
                           edgecolor="white", linewidth=0.3, zorder=2)
                median = float(np.median(values))
                ax.plot([index - 0.22, index + 0.22], [median, median],
                        color="black", lw=2.6, zorder=3)
            ax.set_title(f"{regime.replace('_', ' ')} · {label}")
            ax.set_xticks(range(3), [SCENARIO_LABELS[s] for s in SCENARIOS])
            ax.set_ylim(-0.04, 1.04)
            ax.set_ylabel(label)
    fig.suptitle("Paired seeds · N=500 · 20 seeds · tail rounds 800–999 · black line = median")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    path = figures / "fig05_bimodality_paired_seeds.png"
    _save(fig, path)
    return path


def _figure06(raw: Path, figures: Path) -> Path:
    frames = {scenario: pd.read_csv(raw / f"phase3_main_healthy_start_{scenario}.csv")
              for scenario in SCENARIOS}
    summary = pd.read_csv(raw / "phase3_seed_summary.csv")
    summary = summary[(summary.experiment == "main") &
                      (summary.N == 500) & (summary.init_regime == "healthy_start")]
    fig, axes = plt.subplots(2, 2, figsize=(11.7, 8.3))
    for scenario, frame in frames.items():
        color = SCENARIO_COLORS[scenario]
        label = SCENARIO_LABELS[scenario]
        _round_band(axes[0, 0], frame, "stuck_share", color, label, limit=100)
        _round_band(axes[0, 1], frame, "v_C_share", color, label, limit=100)
        _round_band(axes[1, 0], frame, "nakamoto", color, label)
    axes[0, 0].set(title="(a) Frozen vote share · rounds 0–99", xlabel="Round", ylabel="Share of total vote weight")
    axes[0, 1].set(title="(b) Colluder effective vote share · rounds 0–99", xlabel="Round", ylabel="Share of total vote weight")
    axes[1, 0].set(title="(c) Nakamoto coefficient · median + IQR", xlabel="Round", ylabel="Delegates for >50%")
    axes[0, 1].legend(frameon=False, loc="best")

    ax = axes[1, 1]
    rng = np.random.default_rng(606)
    for scenario_index, scenario in enumerate(SCENARIOS):
        group = summary[summary.scenario == scenario]
        for offset, field, color, name in ((-0.16, "tail_mean_gini_all", "#CC79A7", "Gini all"),
                                           (0.16, "tail_mean_shannon_entropy_norm", "#009E73", "Entropy norm")):
            position = scenario_index + offset
            values = group[field].to_numpy(dtype=float)
            ax.boxplot(values, positions=[position], widths=0.23, patch_artist=True,
                       showfliers=False, manage_ticks=False,
                       boxprops={"facecolor": color, "alpha": 0.35, "edgecolor": color},
                       medianprops={"color": "black", "linewidth": 1.4},
                       whiskerprops={"color": color}, capprops={"color": color})
            ax.scatter(position + rng.uniform(-0.04, 0.04, len(values)), values,
                       s=11, color=color, alpha=0.7, edgecolor="none")
    ax.set_xticks(range(3), [SCENARIO_LABELS[s] for s in SCENARIOS])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Tail seed-level mean")
    ax.set_title("(d) Concentration · rounds 800–999")
    ax.plot([], [], color="#CC79A7", lw=5, alpha=0.5, label="Gini all")
    ax.plot([], [], color="#009E73", lw=5, alpha=0.5, label="Entropy norm")
    ax.legend(frameon=False, loc="upper right")
    fig.suptitle("Early network indicators and concentration · healthy start · N=500 · 20 seeds")
    fig.text(0.5, 0.005, "Gini all is shown with active-delegate count in the tables; Gini active alone can be zero for one delegate.",
             ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    path = figures / "fig06_concentration_and_early_mechanism.png"
    _save(fig, path)
    return path


def _figure07(raw: Path, figures: Path) -> Path:
    summary = pd.read_csv(raw / "phase3_seed_summary.csv")
    summary = summary[summary.init_regime == "apathy_high"]
    fig, axes = plt.subplots(1, 3, figsize=(13.4, 4.6))
    rng = np.random.default_rng(707)
    panels = (("tail_capture_rate", "Tail capture rate"),
              ("tail_mean_x_A_count", "Tail active voters x_A"),
              ("tail_mean_nakamoto", "Tail Nakamoto coefficient"))
    for ax, (field, label) in zip(axes, panels):
        for index, scenario in enumerate(SCENARIOS):
            for n, offset, color in ((500, -0.17, "#0072B2"), (1000, 0.17, "#E69F00")):
                subset = summary[(summary.N == n) & (summary.scenario == scenario)]
                values = subset[field].dropna().to_numpy(dtype=float)
                median = float(np.median(values))
                q25, q75 = np.quantile(values, [0.25, 0.75])
                position = index + offset
                ax.errorbar(position, median, yerr=np.array([[median - q25], [q75 - median]]),
                            fmt="o", color=color, capsize=5, ms=7, lw=2, zorder=3,
                            label=f"N={n} ({len(values)} seeds)" if index == 0 else None)
                ax.scatter(position + rng.uniform(-0.055, 0.055, len(values)), values,
                           color=color, s=16, alpha=0.55, edgecolor="none", zorder=2)
        ax.set_xticks(range(3), [SCENARIO_LABELS[s] for s in SCENARIOS])
        ax.set_title(label)
        ax.set_ylabel(label)
        ax.set_xlim(-0.5, 2.5)
    axes[0].set_ylim(-0.04, 1.04)
    axes[1].set_ylim(-0.02, None)
    axes[0].legend(frameon=False, loc="lower left")
    fig.suptitle("Scale robustness · apathy-high start · tail rounds 800–999 · median and IQR")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    path = figures / "fig07_scale_robustness.png"
    _save(fig, path)
    return path


def save_phase4_figures(raw_directory: str | Path, figure_directory: str | Path) -> tuple[Path, ...]:
    """Render fig03–fig07 exclusively from saved CSV files."""
    raw, figures = Path(raw_directory), Path(figure_directory)
    figures.mkdir(parents=True, exist_ok=True)
    _publication_style()
    return (
        _figure03(raw, figures), _figure04(raw, figures), _figure05(raw, figures),
        _figure06(raw, figures), _figure07(raw, figures),
    )
