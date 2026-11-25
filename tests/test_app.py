"""Phase 5.2 interaction checks for the local Plotly dashboard."""

import pytest
from streamlit.testing.v1 import AppTest


def test_ode_custom_start_recomputes_interactive_simplex():
    view = AppTest.from_string("import app\napp.ode_tab()", default_timeout=60).run()
    assert not view.exception and len(view.get("plotly_chart")) == 1
    start_a = next(slider for slider in view.slider if slider.key == "ode_start_a")
    start_c = next(slider for slider in view.slider if slider.key == "ode_start_c")
    start_a.set_value(0.3)
    start_c.set_value(0.2)
    view.button(key="ode_run").click().run()
    assert not view.exception and len(view.get("plotly_chart")) == 1
    assert view.session_state["ode_result"][3] == pytest.approx((0.3, 0.5, 0.2))
    assert all(row in {"Đỉnh", "Cạnh", "Nội miền"} for row in view.dataframe[0].value["Loại"])


def test_ode_rejects_initial_shares_over_one():
    view = AppTest.from_string("import app\napp.ode_tab()", default_timeout=60).run()
    next(slider for slider in view.slider if slider.key == "ode_start_a").set_value(0.8)
    next(slider for slider in view.slider if slider.key == "ode_start_c").set_value(0.4)
    view.button(key="ode_run").click().run()
    assert not view.exception and len(view.error) == 1
    assert len(view.get("plotly_chart")) == 0


def test_network_and_research_plotly_views_render():
    network = AppTest.from_string("import app\napp.network_tab()", default_timeout=30).run()
    assert not network.exception and len(network.get("plotly_chart")) == 1
    research = AppTest.from_string("import app\napp.research_tab(app.empirical_sample()[1])",
                                   default_timeout=30).run()
    assert not research.exception and len(research.get("plotly_chart")) == 1


def test_live_scrubber_reads_existing_result_without_recompute():
    view = AppTest.from_string("import app\napp.live_tab(*app.empirical_sample())",
                               default_timeout=60).run()
    view.slider[0].set_value(100)
    view.slider[1].set_value(100)
    view.button[0].click().run()
    assert not view.exception and len(view.get("plotly_chart")) == 5
    elapsed = view.session_state["live_elapsed"]
    scrub = next(slider for slider in view.slider if slider.key == "live_scrub_round")
    scrub.set_value(45).run()
    assert not view.exception and len(view.get("plotly_chart")) == 5
    assert view.session_state["live_elapsed"] == elapsed
    assert view.session_state["live_scrub_round"] == 45
    assert len(view.dataframe[-1].value) == 3
