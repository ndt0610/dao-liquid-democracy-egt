# Calibration data

`snapshot_sample.csv` contains all 832 positive voter-VP values returned for one closed Arbitrum Foundation proposal. These are observed Snapshot `vote.vp` values for wallets that voted, not all eligible wallets or guaranteed raw token balances. `snapshot_meta.json` records the exact proposal, strategy, retrieval date, page completeness, SHA-256 checksum, and descriptive tail fit. Regenerate with `../scripts/fetch_snapshot_data.py`; the fetch fails rather than writing incomplete or synthetic data. See `../docs/history/PHASE5_DESIGN.md` for the scientific boundary.
