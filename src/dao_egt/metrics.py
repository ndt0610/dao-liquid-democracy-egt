"""Phase-2 concentration metrics for effective delegate voting power."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class VotingMetrics:
    V_tot: float
    active_delegate_count: int
    gini_active: float
    gini_all: float
    nakamoto: float
    shannon_entropy: float
    shannon_entropy_norm: float


def gini_coefficient(values: np.ndarray) -> float:
    """Gini of a nonnegative vector; NaN when total vote power is zero.

    A single positive holder has Gini 0 on the active subset by definition.
    Always report active_delegate_count and gini_all alongside gini_active.
    """
    values = np.asarray(values, dtype=float)
    if values.ndim != 1 or not np.all(np.isfinite(values)) or np.any(values < 0):
        raise ValueError("Gini input must be a finite nonnegative vector")
    n = len(values)
    total = float(values.sum())
    if n == 0 or total == 0:
        return float("nan")
    ordered = np.sort(values)
    coefficients = 2 * np.arange(1, n + 1) - n - 1
    return float(np.dot(coefficients, ordered) / (n * total))


def voting_metrics(vp_eff: np.ndarray) -> VotingMetrics:
    """Compute all Phase-2 delegate concentration indicators from a NumPy vector."""
    vp = np.asarray(vp_eff, dtype=float)
    if vp.ndim != 1 or len(vp) == 0 or not np.all(np.isfinite(vp)) or np.any(vp < 0):
        raise ValueError("Effective vote power must be a nonempty, finite, nonnegative vector")
    active = vp[vp > 0]
    total = float(vp.sum())
    count = len(active)
    if total == 0:
        nan = float("nan")
        return VotingMetrics(total, 0, nan, nan, nan, nan, nan)

    descending = np.sort(active)[::-1]
    nakamoto = int(np.searchsorted(np.cumsum(descending), 0.5 * total, side="right") + 1)
    probs = active / total
    entropy = float(-np.sum(probs * np.log2(probs)))
    # For N=1 the normalization denominator is zero; assign the only possible
    # (fully concentrated) state a normalized entropy of zero.
    normalized_entropy = entropy / np.log2(len(vp)) if len(vp) > 1 else 0.0
    return VotingMetrics(
        total, count, gini_coefficient(active), gini_coefficient(vp),
        float(nakamoto), entropy, float(normalized_entropy),
    )
