"""Create figures from saved CSV; --phase1 optionally regenerates ODE figures."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.math_model import ModelParams  # noqa: E402
from dao_egt.plotting import save_phase_figures, save_phase4_figures  # noqa: E402


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase1", action="store_true", help="also regenerate fig01/fig02 from the analytical ODE")
    args = parser.parse_args()
    figures = ROOT / "results" / "figures"
    if args.phase1:
        params = ModelParams(**json.loads((ROOT / "configs" / "analytical_default.json").read_text(encoding="utf-8")))
        for path in save_phase_figures(figures, params):
            print(path)
    for path in save_phase4_figures(ROOT / "results" / "raw", figures):
        print(path)
