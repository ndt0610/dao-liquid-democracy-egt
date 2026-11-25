"""Phase-4 summaries and paired inference from saved Phase-3 CSV data."""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon


GROUP_KEYS = ("experiment", "N", "init_regime", "scenario")
PAIR_KEYS = ("experiment", "N", "init_regime")
SUMMARY_METRICS = {
    "capture_rate": "capture_rate",
    "no_quorum_rate": "no_quorum_rate",
    "x_A_count": "mean_x_A_count",
    "x_D_count": "mean_x_D_count",
    "x_C_count": "mean_x_C_count",
    "stuck_share": "mean_stuck_share",
    "active_delegate_count": "mean_active_delegates",
    "gini_active": "mean_gini_active",
    "gini_all": "mean_gini_all",
    "nakamoto": "mean_nakamoto",
    "shannon_entropy_norm": "mean_shannon_entropy_norm",
}
PAIR_METRICS = (
    "tail_capture_rate", "tail_mean_x_A_count", "tail_mean_nakamoto",
    "tail_mean_gini_all", "tail_mean_shannon_entropy_norm",
)
COMPARISONS = (
    ("quadratic", "baseline"),
    ("cap_depth", "baseline"),
    ("quadratic", "cap_depth"),
)
EARLY_METRICS = (
    "v_A_share", "v_C_share", "stuck_share", "gini_all", "nakamoto",
    "active_delegate_count",
)


def _distribution(values: Iterable[float]) -> dict[str, float | int]:
    data = np.asarray(list(values), dtype=float)
    valid = data[np.isfinite(data)]
    return {
        "valid_seeds": int(len(valid)),
        "mean": float(np.mean(valid)) if len(valid) else float("nan"),
        "sd": float(np.std(valid, ddof=1)) if len(valid) > 1 else float("nan"),
        "median": float(np.median(valid)) if len(valid) else float("nan"),
        "q25": float(np.quantile(valid, 0.25)) if len(valid) else float("nan"),
        "q75": float(np.quantile(valid, 0.75)) if len(valid) else float("nan"),
    }


def main_summary(seed_summary: pd.DataFrame, aggregate_summary: pd.DataFrame) -> pd.DataFrame:
    """Long-form 9-group × 11-metric table, with all and tail statistics."""
    required = set(GROUP_KEYS) | {f"{window}_{source}" for source in SUMMARY_METRICS.values()
                                   for window in ("all", "tail")}
    if missing := required - set(seed_summary.columns):
        raise ValueError(f"Missing seed summary columns: {sorted(missing)}")
    if not set(GROUP_KEYS).issubset(aggregate_summary.columns):
        raise ValueError("Aggregate summary lacks group keys")
    aggregate_keys = set(map(tuple, aggregate_summary[list(GROUP_KEYS)].itertuples(index=False, name=None)))
    rows = []
    for key, group in seed_summary.groupby(list(GROUP_KEYS), sort=True):
        if key not in aggregate_keys:
            raise ValueError(f"Seed group missing from aggregate CSV: {key}")
        tail_capture = group["tail_capture_rate"].to_numpy(dtype=float)
        zero = int(np.count_nonzero(tail_capture == 0))
        full = int(np.count_nonzero(tail_capture == 1))
        mixed = int(len(group) - zero - full)
        for metric, source in SUMMARY_METRICS.items():
            row: dict[str, object] = dict(zip(GROUP_KEYS, key))
            row.update(metric=metric, n_seeds=len(group),
                       n_seeds_zero_tail_capture=zero,
                       n_seeds_full_tail_capture=full,
                       n_seeds_mixed=mixed)
            for window in ("all", "tail"):
                stats = _distribution(group[f"{window}_{source}"])
                row.update({f"{window}_{name}": value for name, value in stats.items()})
            rows.append(row)
    return pd.DataFrame(rows)


def holm_adjust(p_values: Iterable[float]) -> np.ndarray:
    """Holm-Bonferroni adjusted p values; NaNs remain NaN."""
    p = np.asarray(list(p_values), dtype=float)
    adjusted = np.full(len(p), np.nan)
    valid_indices = np.flatnonzero(np.isfinite(p))
    if len(valid_indices) == 0:
        return adjusted
    ordered = valid_indices[np.argsort(p[valid_indices], kind="stable")]
    running = 0.0
    m = len(ordered)
    for rank, index in enumerate(ordered):
        running = max(running, min(1.0, (m - rank) * p[index]))
        adjusted[index] = running
    return adjusted


def paired_wilcoxon(left: Iterable[float], right: Iterable[float],
                    higher_is_better: bool) -> dict[str, float | int]:
    """Two-sided signed-rank test with paired NaN deletion and all-zero safety."""
    a = np.asarray(list(left), dtype=float)
    b = np.asarray(list(right), dtype=float)
    if a.shape != b.shape:
        raise ValueError("Paired vectors must have equal shape")
    valid = np.isfinite(a) & np.isfinite(b)
    diff = a[valid] - b[valid]
    nonzero = diff[diff != 0]
    direction = 1 if higher_is_better else -1
    if len(diff) == 0:
        statistic = p_value = float("nan")
    elif len(nonzero) == 0:
        statistic, p_value = 0.0, 1.0
    else:
        result = wilcoxon(nonzero, alternative="two-sided", zero_method="wilcox", method="auto")
        statistic, p_value = float(result.statistic), float(result.pvalue)
    return {
        "n_pairs": int(len(diff)), "n_nonzero": int(len(nonzero)),
        "median_diff": float(np.median(diff)) if len(diff) else float("nan"),
        "mean_diff": float(np.mean(diff)) if len(diff) else float("nan"),
        "n_improved": int(np.count_nonzero(direction * diff > 0)),
        "n_worsened": int(np.count_nonzero(direction * diff < 0)),
        "n_tied": int(np.count_nonzero(diff == 0)),
        "wilcoxon_stat": statistic, "p_value": p_value,
    }


def paired_tests(seed_summary: pd.DataFrame) -> pd.DataFrame:
    """Apply Holm within each experiment/regime/comparison family of 5 metrics."""
    rows = []
    for key, group in seed_summary.groupby(list(PAIR_KEYS), sort=True):
        for left_name, right_name in COMPARISONS:
            left = group[group.scenario == left_name].set_index("seed")
            right = group[group.scenario == right_name].set_index("seed")
            paired_seeds = left.index.intersection(right.index).sort_values()
            for metric in PAIR_METRICS:
                higher_is_better = metric in {
                    "tail_mean_x_A_count", "tail_mean_nakamoto", "tail_mean_shannon_entropy_norm",
                }
                row: dict[str, object] = dict(zip(PAIR_KEYS, key))
                row.update(comparison=f"{left_name} vs {right_name}",
                           left_scenario=left_name, right_scenario=right_name,
                           metric=metric, better_direction="higher" if higher_is_better else "lower")
                row.update(paired_wilcoxon(left.loc[paired_seeds, metric],
                                           right.loc[paired_seeds, metric], higher_is_better))
                rows.append(row)
    result = pd.DataFrame(rows)
    result["p_value_holm"] = np.nan
    family_keys = ["experiment", "N", "init_regime", "comparison"]
    for _, indices in result.groupby(family_keys, sort=False).groups.items():
        result.loc[indices, "p_value_holm"] = holm_adjust(result.loc[indices, "p_value"])
    return result


def early_mechanism(trajectories: dict[tuple[str, int, str, str], pd.DataFrame]) -> pd.DataFrame:
    """Aggregate first-50 and round-0 diagnostics from saved trajectories."""
    rows = []
    for key, trajectory in sorted(trajectories.items()):
        per_seed: list[dict[str, float]] = []
        for _, seed_frame in trajectory.groupby("seed", sort=True):
            early = seed_frame[seed_frame["round"] < 50]
            first = seed_frame[seed_frame["round"] == 0]
            capture_rounds = seed_frame.loc[seed_frame["captured"] == 1, "round"]
            item: dict[str, float] = {
                "early_capture_rate": float(early.captured.mean()),
                "round0_capture_rate": float(first.captured.iloc[0]),
                "first_capture_round": float(capture_rounds.iloc[0]) if len(capture_rounds) else float("nan"),
            }
            for metric in EARLY_METRICS:
                item[f"early_{metric}"] = float(early[metric].mean())
                item[f"round0_{metric}"] = float(first[metric].iloc[0])
            per_seed.append(item)
        seed_data = pd.DataFrame(per_seed)
        row: dict[str, object] = dict(zip(GROUP_KEYS, key))
        row["n_seeds"] = len(per_seed)
        first_capture = seed_data.first_capture_round.to_numpy()
        row["n_seeds_ever_captured"] = int(np.count_nonzero(np.isfinite(first_capture)))
        row["n_seeds_never_captured"] = int(np.count_nonzero(~np.isfinite(first_capture)))
        for metric in seed_data.columns:
            stats = _distribution(seed_data[metric])
            row[f"{metric}_mean"] = stats["mean"]
            row[f"{metric}_median"] = stats["median"]
        rows.append(row)
    return pd.DataFrame(rows)
