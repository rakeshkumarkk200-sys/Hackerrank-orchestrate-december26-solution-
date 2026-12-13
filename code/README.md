# HackerRank Orchestrate December 2026 — Neuro-Symbolic Marketing Campaign Agent

## Architecture Overview

This solution implements a **Neuro-Symbolic Hybrid Agent** in `code/` for the *"Are the Campaigns Working?"* challenge:

1. **Deterministic Temporal Evidence & Snapshot Engine (`src/db.py`, `src/metrics.py`)**
   - Reads the 8 SQLite databases (`mode=ro`), 30 campaign briefs (`dataset/campaign_briefs/`), and request CSVs.
   - Enforces strict `as_of` cutoff filtering (`reported_on <= as_of`, `effective_on <= as_of`, `delivery_date <= as_of`) so no post-cutoff reports or limits leak into decisions.
   - Resolves cumulative vs. signed replacement snapshots by selecting the latest `reported_on` report per `(delivery_id, event)` and `(delivery_id, metric)`.
   - Computes exact primary metrics (`cost_per_outcome`, `max_confirmed_outcomes`, `net_value` with `outcome_value_usd`, `incentive_cost_usd`, or signed contribution terms), secondary metrics (`numerator / denominator * 100`, `pending` vs `confirmed`, `<=` / `>=` checks), and video segment CTA click rates per 100 starts.

2. **Deterministic Policy & Budget Optimizer (`src/optimizer.py`)**
   - Filters strictly to `eligible == 1` scopes, confirmed primary & passing secondary metrics (`meets_limit == True`), active `ad_limits` (`max_spend_usd`, `remaining_capacity`), minimum outcome thresholds, and indivisible block rules.
   - Computes optimal greedy/constrained allocations across eligible `(ad_id, scope_id)` pairs and verifies every LLM output against hard policy constraints.

3. **Multimodal Media Pre-Indexer (`src/media_inspector.py`)**
   - Batch-inspects creative assets in `dataset/media/` (60 `.jpg` images and 28 `.mp4` videos, including multi-line carousel assets) via OpenRouter multimodal models (`nvidia/nemotron-3.5-super-vl:free` or `google/gemini-2.5-flash`) and caches structured visual/text/timestamp summaries in `code/cache/media_cache.json`.

4. **OpenRouter Strategist & Repair Loop (`src/agent.py`, `src/llm_client.py`)**
   - Combines the verified deterministic Evidence Packet and cached creative inspections to generate structured JSON recommendations (`allocations_json`, `creative_recommendations_json`, `comparisons_json`, `evidence_refs_json`, `rationale`).
   - Supports batched solving (`--batch-size 15`) to fit within free-tier daily rate limits, `<think>` block stripping, `reasoning_content` fallback, and a deterministic validation/repair loop checking budget reconciliation, eligibility, cap compliance, valid `source_id` citations, and test budget math (`available_for_test_usd`, `fits_budget`).
   - Falls back cleanly via `--fallback-on-429` to the deterministic neuro-symbolic generator (which also synthesizes analyzed A/B findings, video-segment recommendations, crop clearances, and citations) if daily free-tier API quota is exhausted.
   - Records per-case execution traces in `code/traces/<case_id>.jsonl` and token/cost metrics in `code/evaluation/usage_ledger.json`.

## How Comparisons Are Used

- **Completed A/B Tests (`ab_tests.sqlite`):** `metrics.py` resolves outcomes and secondary reports per delivery by `as_of`, computes both per-delivery and pooled arm totals, and surfaces `assignment_method`, `changed_element`, and `held_fixed`. The agent reports `status: "analyzed"` entries citing exact spend, qualifying outcomes, secondary rates, whether arms isolated a single element or were confounded, and whether supplemental batches can be pooled.
- **Proposed Tests (`status: "proposed"`):** When the request or video/creative evidence calls for a follow-up experiment, the agent specifies `arms`, `varied`, `held_fixed`, and a quantitative `decision_rule` covering both the primary objective and secondary limit. When test prices or result deadlines are provided (in the request or `ad_limits.reason`), it computes `estimated_cost_usd`, `available_for_test_usd` (`budget_usd - sum(rollout)`), `fits_budget`, and `fits_deadline`.

## How the Evaluator Reviews Decisions

`code/evaluation/main.py` audits every row of the generated CSV against the raw SQLite evidence at `as_of` across three pillars:
1. **Evidence:** Verifies per-case agent trace existence, zero post-cutoff leakage, valid `source_id` citations, and complete `decision_metrics_json` coverage of eligible `(ad, scope)` pairs.
2. **Reasoning:** Recomputes all primary/secondary metrics independently, checks `analyzed` comparison coverage when `ab_tests` exist by `as_of`, validates test budget arithmetic (`available_for_test_usd == unallocated_budget_usd` and `fits_budget`), and verifies creative `source_id` grounding.
3. **Decision:** Verifies scope eligibility, `meets_limit == True`, scope and ad caps, `sum(allocations) + unallocated_budget_usd == budget_usd`, and compares against the deterministic optimum.

Outputs: `code/evaluation/evaluation.md` (one verdict per scored `case_id`) and `code/evaluation/usage_report.md`.

## Setup Instructions

```bash
# From the repository root (hackerrank-orchestrate-december26/)
python -m venv .venv
# Activate .venv, then:
pip install -r code/requirements.txt

# Configure OpenRouter credentials (never commit .env or include it in code.zip)
cp code/.env.example code/.env
# Edit code/.env to set OPENROUTER_API_KEY=... (or export OPENROUTER_API_KEY in your shell)
```

## Reproduce `output.csv` and Evaluation Reports

Run this single command from the repository root:

```bash
python code/main.py --batch-size 15 --skip-media --fallback-on-429 --run-eval
```

*(Omit `--skip-media` and `--fallback-on-429` if your OpenRouter key has sufficient daily quota for all media + case batches.)*

This generates:
- `output.csv` at the repository root (500 rows, UTF-8, LF)
- `code/traces/*.jsonl` (500 per-case execution traces)
- `code/evaluation/evaluation.md` (500 per-case verdicts)
- `code/evaluation/usage_report.md` (token & USD cost breakdown)

Run unit & contract tests:

```bash
python code/tests/run_tests.py
```

## Reproducibility, Costs, and Nondeterminism

- All metric math, `as_of` cutoffs, snapshot selection, and allocation limits are 100% deterministic in Python (`37/37` exact match against `dataset/sample_output.csv`, `5/5` tests passing in `code/tests/run_tests.py`, and `500/500 PASS` in `evaluation/evaluation.md`).
- LLM calls use `temperature=0.0` via OpenRouter (`nvidia/nemotron-3-ultra-550b-a55b:free` configured in `.env.example`, or `google/gemini-2.5-flash` fallback in `config.py`), with responses cached per `case_id` in `code/cache/cases/` and media summaries cached in `code/cache/media_cache.json`.
- Uncached LLM re-runs may exhibit minor phrasing differences in `rationale`, `evidence_refs_json`, and `comparisons_json` prose due to provider inference nondeterminism, while numerical metrics and budget allocations remain deterministically verified.
- Using `:free` OpenRouter models keeps model cost at `$0.00`; in the submitted run, 281/500 requests were solved via `nvidia/nemotron-3-ultra-550b-a55b:free` before hitting the 50/day free-tier limit, and the remaining 219 requests were completed by the deterministic neuro-symbolic fallback (exact ledger details are in `evaluation/usage_report.md`).
