"""Fetch one complete, public Snapshot proposal's observed voter VP."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.snapshot_data import VERIFIED_PROPOSAL_ID, acquire_sample  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal-id", default=VERIFIED_PROPOSAL_ID)
    args = parser.parse_args()
    sample, meta = acquire_sample(args.proposal_id)
    output = ROOT / "data"
    output.mkdir(exist_ok=True)
    csv_bytes = sample.to_csv(index=False, lineterminator="\n").encode("utf-8")
    (output / "snapshot_sample.csv").write_bytes(csv_bytes)
    (output / "snapshot_meta.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    fit = meta["tail_fit"]
    print(f"Snapshot: {meta['space']} / {meta['proposal_id']}")
    print(f"Complete votes: {meta['raw_vote_rows']} across pages {meta['page_counts']}")
    print(f"Positive unique voters: {meta['positive_unique_voters']}")
    if "alpha_hat" in fit:
        print(f"Upper-tail alpha={fit['alpha_hat']:.4f}, CI95=[{fit['alpha_ci95_low']:.4f}, "
              f"{fit['alpha_ci95_high']:.4f}], KS={fit['ks']:.4f}")
    else:
        print(f"Upper-tail fit not estimable: {fit['reason']}")


if __name__ == "__main__":
    main()
