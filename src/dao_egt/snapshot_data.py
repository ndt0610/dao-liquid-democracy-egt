"""Reproducible Snapshot voter-VP acquisition and descriptive tail statistics."""

from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd

ENDPOINT = "https://hub.snapshot.org/graphql"
VERIFIED_PROPOSAL_ID = "0x83774601c51c3d35a5247d19dcef0651cde49aafa72e5eaf6f3f263411441e17"
TRANSIENT_STATUS = {429, 502, 503, 504}

PROPOSAL_QUERY = """query($id: String!) {
  proposal(id: $id) {
    id title votes end state privacy type strategies { name } space { id }
  }
}"""
VOTES_QUERY = """query($id: String!, $first: Int!, $skip: Int!) {
  votes(first: $first, skip: $skip, where: {proposal: $id},
        orderBy: "created", orderDirection: asc) {
    id voter vp vp_state created
  }
}"""


def graphql(query: str, variables: dict, *, endpoint: str = ENDPOINT,
            timeout: int = 25, attempts: int = 4) -> dict:
    """POST one Hub query with bounded retries for transient transport errors."""
    body = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    request = Request(endpoint, data=body, headers={
        "Content-Type": "application/json", "User-Agent": "dao-egt-research/1.0",
    }, method="POST")
    for attempt in range(attempts):
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = json.load(response)
            if payload.get("errors"):
                raise ValueError(f"Snapshot GraphQL error: {payload['errors']}")
            if not isinstance(payload.get("data"), dict):
                raise ValueError("Snapshot response has no data object")
            return payload["data"]
        except HTTPError as exc:
            if exc.code not in TRANSIENT_STATUS or attempt == attempts - 1:
                raise RuntimeError(f"Snapshot HTTP {exc.code} after {attempt + 1} attempt(s)") from exc
        except (URLError, TimeoutError) as exc:
            if attempt == attempts - 1:
                raise RuntimeError(f"Snapshot transport failed after {attempts} attempts: {exc}") from exc
        time.sleep(min(2 ** attempt, 8))
    raise AssertionError("unreachable")


def fetch_complete_votes(proposal_id: str, expected_votes: int, *, page_size: int = 500,
                         fetch=graphql) -> tuple[list[dict], list[int]]:
    """Fetch all vote pages; reject truncation, repeated IDs, or Hub count drift."""
    if not 0 < expected_votes <= 5000 or not 0 < page_size <= 1000:
        raise ValueError("Invalid vote count or page size")
    rows: list[dict] = []
    pages: list[int] = []
    for skip in range(0, expected_votes + page_size, page_size):
        batch = fetch(VOTES_QUERY, {"id": proposal_id, "first": page_size, "skip": skip}).get("votes")
        if not isinstance(batch, list):
            raise ValueError("Snapshot votes page is missing")
        rows.extend(batch)
        pages.append(len(batch))
        if len(batch) < page_size:
            break
    if len(rows) != expected_votes:
        raise ValueError(f"Incomplete or changed Snapshot vote count: got {len(rows)}, expected {expected_votes}")
    ids = [row.get("id") for row in rows]
    if len(set(ids)) != len(ids):
        raise ValueError("Repeated vote IDs across pages; pagination was unstable")
    return rows, pages


def clean_votes(rows: list[dict]) -> tuple[pd.DataFrame, dict]:
    """Keep latest vote per voter, then retain positive finite recorded VP."""
    if not rows:
        raise ValueError("Snapshot returned no votes")
    raw = pd.DataFrame(rows).rename(columns={"id": "vote_id"})
    required = {"vote_id", "voter", "vp", "created"}
    if not required.issubset(raw.columns):
        raise ValueError(f"Vote fields missing: {sorted(required - set(raw.columns))}")
    raw["voter"] = raw.voter.astype(str).str.lower()
    if raw.voter.eq("").any() or raw.vote_id.isna().any():
        raise ValueError("Vote with missing voter or ID")
    raw["created"] = pd.to_numeric(raw.created, errors="raise").astype("int64")
    raw["vp"] = pd.to_numeric(raw.vp, errors="coerce")
    # Stable sorting makes the final row deterministic for equal timestamps.
    latest = raw.sort_values(["created", "vote_id"], kind="stable").drop_duplicates("voter", keep="last")
    valid = latest[np.isfinite(latest.vp) & (latest.vp > 0)].copy()
    valid = valid[["voter", "vp", "vote_id", "created"]].sort_values("voter").reset_index(drop=True)
    counts = {
        "raw_vote_rows": len(rows), "unique_voters": int(len(latest)),
        "duplicate_voter_rows": int(len(raw) - len(latest)),
        "nonpositive_or_invalid_vp": int(len(latest) - len(valid)),
        "positive_unique_voters": int(len(valid)),
    }
    return valid, counts


def fit_pareto_tail(values: np.ndarray, *, quantile: float = 0.8,
                    min_tail: int = 50, bootstrap: int = 200,
                    seed: int = 20261125) -> dict:
    """Descriptive continuous Pareto fit above the observed quantile cutoff."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1 or not np.all(np.isfinite(values)) or np.any(values <= 0):
        raise ValueError("Tail fit needs a positive finite vector")
    xmin = float(np.quantile(values, quantile))
    tail = values[values >= xmin]
    logs = np.log(tail / xmin)
    denominator = float(logs.sum())
    if len(tail) < min_tail or denominator <= 0:
        raise ValueError(f"Pareto tail not estimable: n_tail={len(tail)}, log_sum={denominator}")
    alpha = len(tail) / denominator
    ordered = np.sort(tail)
    fitted_cdf = 1 - (xmin / ordered) ** alpha
    empirical_upper = np.arange(1, len(tail) + 1) / len(tail)
    empirical_lower = np.arange(len(tail)) / len(tail)
    ks = float(max(np.max(np.abs(empirical_upper - fitted_cdf)),
                   np.max(np.abs(empirical_lower - fitted_cdf))))
    rng = np.random.default_rng(seed)
    estimates = []
    for _ in range(bootstrap):
        sample_logs = rng.choice(logs, size=len(logs), replace=True)
        total = float(sample_logs.sum())
        if total > 0:
            estimates.append(len(logs) / total)
    if len(estimates) < max(2, bootstrap // 2):
        raise ValueError("Bootstrap tail interval not estimable")
    low, high = np.quantile(estimates, [0.025, 0.975])
    return {"quantile": quantile, "xmin": xmin, "n_tail": len(tail),
            "alpha_hat": float(alpha), "ks": ks,
            "alpha_ci95_low": float(low), "alpha_ci95_high": float(high),
            "bootstrap_replicates": bootstrap, "bootstrap_seed": seed}


def acquire_sample(proposal_id: str = VERIFIED_PROPOSAL_ID, *, fetch=graphql,
                   minimum_positive: int = 500) -> tuple[pd.DataFrame, dict]:
    proposal = fetch(PROPOSAL_QUERY, {"id": proposal_id}).get("proposal")
    if not isinstance(proposal, dict) or proposal.get("id") != proposal_id:
        raise ValueError("Snapshot proposal not found or ID changed")
    if proposal.get("state") != "closed" or proposal.get("privacy") not in ("", None):
        raise ValueError("Proposal must be closed and public")
    expected = int(proposal["votes"])
    if not 600 <= expected <= 2500:
        raise ValueError(f"Proposal has {expected} votes; expected 600–2500")
    rows, pages = fetch_complete_votes(proposal_id, expected, fetch=fetch)
    sample, counts = clean_votes(rows)
    if len(sample) < minimum_positive:
        raise ValueError(f"Only {len(sample)} positive unique voters; need {minimum_positive}")
    try:
        fit = fit_pareto_tail(sample.vp.to_numpy())
    except ValueError as exc:
        fit = {"status": "not_estimable", "reason": str(exc), "quantile": 0.8}
    csv_bytes = sample.to_csv(index=False, lineterminator="\n").encode("utf-8")
    meta = {
        "source": ENDPOINT, "space": proposal["space"]["id"],
        "proposal_id": proposal_id, "title": proposal["title"],
        "closed_at_utc": datetime.fromtimestamp(int(proposal["end"]), timezone.utc).isoformat(),
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "proposal_state": proposal["state"], "proposal_privacy": proposal.get("privacy"),
        "proposal_type": proposal.get("type"), "strategies": proposal.get("strategies", []),
        "expected_votes": expected, "page_size": 500, "page_counts": pages,
        "complete": True, **counts, "tail_fit": fit,
        "vp_definition": "Snapshot voting power of wallets that voted on this proposal; not all eligible wallets or raw token balances",
        "latest_vote_rule": "largest (created, vote_id) per case-insensitive voter address",
        "csv_sha256": hashlib.sha256(csv_bytes).hexdigest(),
    }
    return sample, meta


def verify_saved_sample(csv_path, meta_path, *, minimum_positive: int = 500) -> pd.DataFrame:
    """Verify provenance, checksum, and values before an empirical run."""
    with open(meta_path, encoding="utf-8") as handle:
        meta = json.load(handle)
    with open(csv_path, "rb") as handle:
        actual = hashlib.sha256(handle.read()).hexdigest()
    if actual != meta.get("csv_sha256") or not meta.get("complete"):
        raise ValueError("Snapshot sample checksum or completeness failed")
    frame = pd.read_csv(csv_path)
    if len(frame) < minimum_positive or len(frame) != meta.get("positive_unique_voters"):
        raise ValueError("Snapshot sample row count failed")
    if frame.voter.str.lower().duplicated().any() or not np.all(np.isfinite(frame.vp)) or (frame.vp <= 0).any():
        raise ValueError("Snapshot sample has duplicate voter or invalid VP")
    return frame
