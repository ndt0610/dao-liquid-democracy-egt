"""Paired empirical-VP sensitivity helpers shared by CLI and web app."""

from __future__ import annotations

import hashlib

import numpy as np
import pandas as pd

from .delegation_graph import TrustNetwork
from .simulation import paired_initial_state


def sample_observed_weights(vp: np.ndarray, n: int, seed: int) -> np.ndarray:
    """Draw n distinct positive observed VP values and normalize their sum."""
    vp = np.asarray(vp, dtype=float)
    if vp.ndim != 1 or not np.all(np.isfinite(vp)) or np.any(vp <= 0):
        raise ValueError("Observed VP must be a positive finite vector")
    if n <= 0 or n > len(vp):
        raise ValueError("Sample size exceeds positive unique voters")
    rng = np.random.default_rng(np.random.SeedSequence([seed, n, 202605]))
    draw = rng.choice(vp, size=n, replace=False)
    return draw / draw.sum()


def paired_observed_state(n: int, regime: str, seed: int,
                          vp: np.ndarray) -> tuple[TrustNetwork, np.ndarray, int, str]:
    """Reuse the Phase-3 graph/labels/round seed while replacing only token weights."""
    base, strategies, round_seed = paired_initial_state(n, regime, seed)
    weights = sample_observed_weights(vp, n, seed)
    network = TrustNetwork(base.adj_indptr, base.adj_indices, weights)
    digest = hashlib.sha256()
    for array in (network.adj_indptr, network.adj_indices,
                  network.token_weights, strategies):
        digest.update(array.tobytes())
    return network, strategies, round_seed, digest.hexdigest()


def comparison_table(observed: pd.DataFrame, phase3: pd.DataFrame,
                     paired_tests: pd.DataFrame) -> pd.DataFrame:
    """Join paired within-observed tests with descriptive matched-seed Phase-3 means."""
    fields = {
        "tail_capture_rate": "capture_rate",
        "tail_mean_x_A_count": "active_A_share",
        "tail_mean_nakamoto": "nakamoto",
        "tail_mean_gini_all": "gini_all",
        "tail_mean_shannon_entropy_norm": "entropy_norm",
    }
    rows = []
    for _, test in paired_tests.iterrows():
        left = test.left_scenario
        right = test.right_scenario
        field = test.metric
        obs_left = observed.loc[observed.scenario == left, field]
        obs_right = observed.loc[observed.scenario == right, field]
        base_left = phase3.loc[phase3.scenario == left, field]
        row = {
            "comparison": test.comparison, "metric": fields[field], "n_pairs": int(test.n_pairs),
            "observed_left_mean": float(obs_left.mean()),
            "observed_right_mean": float(obs_right.mean()),
            "phase3_same_seeds_left_mean": float(base_left.mean()),
            "mean_paired_diff": float(test.mean_diff),
            "median_paired_diff": float(test.median_diff),
            "n_improved": int(test.n_improved), "n_worsened": int(test.n_worsened),
            "n_tied": int(test.n_tied), "wilcoxon_p": float(test.p_value),
            "holm_p": float(test.p_value_holm),
        }
        rows.append(row)
    return pd.DataFrame(rows)
