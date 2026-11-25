import numpy as np
import pytest

from dao_egt.math_model import (
    ModelParams,
    delegation_shares,
    effective_votes,
    find_equilibria_and_stability,
    integrate_trajectory,
    outcome_probabilities,
    payoffs,
    reduced_jacobian,
    replicator_rhs,
)


@pytest.mark.parametrize("initial", [
    (1, 0, 0), (0, 1, 0), (0, 0, 1),
    (0.70, 0.20, 0.10), (0.25, 0.55, 0.20), (0.30, 0.40, 0.30),
])
def test_replicator_preserves_simplex(initial):
    _, states = integrate_trajectory(initial, t_end=120)
    assert np.max(np.abs(states.sum(axis=1) - 1)) < 1e-8
    assert np.min(states) >= -1e-9
    assert np.max(np.abs([replicator_rhs(0, x).sum() for x in states])) < 1e-12


@pytest.mark.parametrize("state", [
    (0, 1, 0), (1, 0, 0), (0, 0, 1),
    (1e-8, 1 - 1e-8, 0), (0.5, 0.5, 0),
])
def test_boundary_values_are_finite(state):
    assert np.all(np.isfinite(delegation_shares(state)))
    assert np.all(np.isfinite(effective_votes(state)))
    assert np.all(np.isfinite(outcome_probabilities(state)))
    assert np.all(np.isfinite(payoffs(state)))
    assert np.all(np.isfinite(replicator_rhs(0, state)))
    assert np.all(np.isfinite(reduced_jacobian(state)))


def test_ad_edge_equilibrium_matches_analytic_share():
    p = ModelParams()
    expected_psi = 1 - (p.c_v - p.c_d) / p.l_d
    edge = [eq for eq in find_equilibria_and_stability(p)
            if eq.kind == "edge" and eq.x_C < 1e-10 and eq.x_A > 0]
    assert len(edge) == 1
    assert delegation_shares(edge[0].state, p)[0] == pytest.approx(expected_psi, abs=1e-10)
    # With eta=1 and x_C=0, psi_A=x_A.
    assert edge[0].x_A == pytest.approx(expected_psi, abs=1e-10)
    assert edge[0].residual < 1e-9


def test_default_model_has_two_distinct_attractors():
    equilibria = find_equilibria_and_stability()
    ad = next(eq for eq in equilibria if eq.kind == "edge" and eq.x_C < 1e-10)
    c = next(eq for eq in equilibria if eq.kind == "vertex" and eq.x_C == 1)
    assert ad.is_lase and ad.is_ess
    assert c.is_lase and c.is_ess
    assert all(np.real(ad.eigenvalues) < 0)
    assert all(np.real(c.eigenvalues) < 0)


def test_probs_are_quorum_gated_and_tie_symmetric():
    p = ModelParams()
    good, capture = outcome_probabilities((0, 1, 0), p)
    assert good == pytest.approx(capture)
    assert good + capture == pytest.approx(1 / (1 + np.exp(p.kappa_q * p.q)))
    good, capture = outcome_probabilities((0.5, 0, 0.5), p)
    assert good == pytest.approx(capture)


def test_invalid_simplex_is_rejected():
    with pytest.raises(ValueError):
        payoffs((0.7, 0.4, -0.1))
