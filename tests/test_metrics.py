import numpy as np
import pytest

from dao_egt.metrics import gini_coefficient, voting_metrics


def test_equal_distribution():
    values = np.ones(4)
    m = voting_metrics(values)
    assert gini_coefficient(values) == pytest.approx(0)
    assert m.gini_active == pytest.approx(0)
    assert m.gini_all == pytest.approx(0)
    assert m.active_delegate_count == 4
    assert m.nakamoto == 3
    assert m.shannon_entropy == pytest.approx(np.log2(4))
    assert m.shannon_entropy_norm == pytest.approx(1)


def test_single_active_delegate_has_zero_active_gini_but_high_all_gini():
    m = voting_metrics(np.array([1.0, 0.0, 0.0, 0.0]))
    assert m.active_delegate_count == 1
    assert m.gini_active == pytest.approx(0.0)
    assert m.gini_all == pytest.approx(3 / 4)
    assert m.nakamoto == 1
    assert m.shannon_entropy == pytest.approx(0.0)


def test_no_turnout_returns_nan_concentration_metrics():
    m = voting_metrics(np.zeros(5))
    assert m.V_tot == 0 and m.active_delegate_count == 0
    for field in ("gini_active", "gini_all", "nakamoto", "shannon_entropy", "shannon_entropy_norm"):
        assert np.isnan(getattr(m, field))


def test_exact_half_requires_both_delegates():
    assert voting_metrics(np.array([0.5, 0.5])).nakamoto == 2


def test_invalid_power_is_rejected():
    with pytest.raises(ValueError):
        voting_metrics(np.array([1.0, -0.1]))
