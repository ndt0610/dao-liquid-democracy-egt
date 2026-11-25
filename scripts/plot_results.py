"""Create Phase-1 figures; no network simulation is run here."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.math_model import ModelParams  # noqa: E402
from dao_egt.plotting import save_phase_figures  # noqa: E402


if __name__ == "__main__":
    params = ModelParams(**json.loads((ROOT / "configs" / "analytical_default.json").read_text(encoding="utf-8")))
    for path in save_phase_figures(ROOT / "results" / "figures", params):
        print(path)
