"""Export Phase-1 equilibrium and sensitivity tables."""

import csv
import json
import sys
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.math_model import ModelParams, find_equilibria_and_stability, sensitivity_sweep  # noqa: E402
from dao_egt.plotting import estimate_capture_basin  # noqa: E402


def write_rows(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise RuntimeError("No equilibrium rows were found")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    p = ModelParams(**json.loads((ROOT / "configs" / "analytical_default.json").read_text(encoding="utf-8")))
    grids = json.loads((ROOT / "configs" / "analytical_sweeps.json").read_text(encoding="utf-8"))
    default = []
    for eq in find_equilibria_and_stability(p):
        default.append({
            "kind": eq.kind, "x_A": eq.x_A, "x_D": eq.x_D, "x_C": eq.x_C,
            "eig1_real": eq.eigenvalues[0].real, "eig1_imag": eq.eigenvalues[0].imag,
            "eig2_real": eq.eigenvalues[1].real, "eig2_imag": eq.eigenvalues[1].imag,
            "is_lase": eq.is_lase, "is_ess": eq.is_ess,
            "stability": eq.stability, "residual": eq.residual,
        })
    out = ROOT / "results" / "raw"
    write_rows(out / "analytical_equilibria_default.csv", default)
    write_rows(out / "analytical_equilibria.csv", sensitivity_sweep(p, grids))
    basin_rows = []
    for name, values in grids.items():
        for value in values:
            captured, total, fraction = estimate_capture_basin(replace(p, **{name: value}))
            basin_rows.append({"sweep_parameter": name, "sweep_value": value,
                               "capture_starts": captured, "total_starts": total,
                               "capture_basin_grid_fraction": fraction,
                               "integration_time": 120, "capture_endpoint_threshold": 0.9})
    write_rows(out / "analytical_basin_estimates.csv", basin_rows)
    print(f"Wrote {len(default)} default equilibria, sensitivity table, and basin grid estimates to {out}")


if __name__ == "__main__":
    main()
