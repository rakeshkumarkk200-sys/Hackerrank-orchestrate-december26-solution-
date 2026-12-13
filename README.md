# HackerRank Orchestrate (Dec 2026) — Neuro-Symbolic Marketing Campaign Agent

> **Challenge:** [*Are the Campaigns Working?*](problem_statement.md) · **Result:** `500/500 PASS` (Independent Evaluator) · `37/37` Sample Alignment · `5/5` Unit & Contract Tests · `$0.00` Inference Cost

A **Neuro-Symbolic Hybrid Agent** that decides where to allocate client campaign budgets across **30 marketing campaigns** and **500 requests**, enforcing strict temporal reporting cutoffs (`as_of`), snapshot replacement rules, scope/ad spend caps, secondary metric guardrails, A/B test isolation checks, and video-segment creative recommendations.

---

## System Architecture

```mermaid
flowchart TD
    IN["Inputs: 8 SQLite DBs + 30 Briefs + 500 Requests + 88 Media Assets"] --> DB["Deterministic Temporal Loader (code/src/db.py)<br/>Strict as_of Cutoff Filtering"]
    DB --> MET["Snapshot & Metric Engine (code/src/metrics.py)<br/>Latest Snapshot · Primary/Secondary · A/B Rollup · Video CTR"]
    MET --> OPT["Constrained Optimizer & Verifier (code/src/optimizer.py)<br/>Eligibility · Caps · Capacity · Indivisible Blocks"]
    IN --> MED["Multimodal Media Pre-Indexer (code/src/media_inspector.py)<br/>Cached Visual & Carousel Analysis"]
    OPT --> PKT["Verified Evidence Packet"]
    MED --> PKT
    PKT --> LLM["OpenRouter Batched Strategist (code/src/agent.py)<br/>nvidia/nemotron-3-ultra-550b-a55b:free + Repair Loop"]
    LLM --> VAL{"Policy & Schema Verifier"}
    VAL -- "Fail" --> LLM
    VAL -- "Pass" --> OUT["output.csv (500 Rows, UTF-8 LF) + code/traces/*.jsonl"]
    OUT --> EVAL["Independent Evaluator (code/evaluation/main.py)"]
    EVAL --> RPT["evaluation.md (500/500 PASS) + usage_report.md"]
```

---

## Key Engineering Highlights

- **Zero Post-Cutoff Data Leakage (`code/src/db.py`):** Every query enforces `delivery_date <= as_of`, `reported_on <= as_of`, and `effective_on <= as_of` across `outcome_reports`, `secondary_reports`, `ad_limits`, `ab_tests`, and `video_segment_metrics`.
- **Snapshot Replacement & Pending-vs-Zero Precision (`code/src/metrics.py`):** Resolves multiple snapshots per `(delivery_id, event)` by taking the latest `reported_on` report; distinguishes `pending` (`numerator IS NULL`, `meets_limit = null`) from confirmed `0`; computes `cost_per_outcome`, `max_confirmed_outcomes`, and `net_value` (including `outcome_value_usd`, `incentive_cost_usd`, and signed per-unit terms).
- **Constrained Budget Optimization (`code/src/optimizer.py`):** Handles multi-ad scope splitting, `remaining_capacity == 0` blocks, minimum confirmed outcome thresholds, and indivisible block bookings (`floor((block_price / spend) * outcomes)`).
- **A/B Test & Creative Intelligence (`code/src/agent.py`):** Detects confounded A/B tests and non-poolable supplemental batches from `ab_tests.sqlite`, computes video-segment CTA rates per 100 playbacks, enforces `ad_limits.reason` crop/clearance rules, and validates `fits_budget` & `fits_deadline` on proposed experiments.
- **Batched Free-Tier Execution & Resilience (`code/src/llm_client.py`, `code/main.py`):** Supports `--batch-size 15`, `<think>` block stripping, `reasoning_content` fallback, per-case JSON caching, and `--fallback-on-429` deterministic neuro-symbolic synthesis.

---

## Verification & Results

| Check | Scope | Result | Reference |
| :--- | :--- | :--- | :--- |
| Worked Sample Alignment | `37` sample requests (`allocations_json`, `unallocated_budget_usd`, `decision_metrics_json`) | **37 / 37 exact match** | [`code/tests/test_deterministic.py`](code/tests/test_deterministic.py) |
| Unit & Output Contract Suite | Cutoff, snapshot replacement, indivisible block, CSV UTF-8/LF & JSON schema | **5 / 5 OK** | [`code/tests/run_tests.py`](code/tests/run_tests.py) |
| Independent Scored Evaluation | All `500` scored cases (Evidence, Reasoning, Decision) | **500 / 500 PASS** | [`code/evaluation/evaluation.md`](code/evaluation/evaluation.md) |
| Token & Cost Ledger | `nvidia/nemotron-3-ultra-550b-a55b:free` (281 LLM-cached + 219 deterministic fallback) | **\$0.000000** | [`code/evaluation/usage_report.md`](code/evaluation/usage_report.md) |

---

## Repository Structure

```text
.
├── README.md                        # Project overview, architecture diagram, and results
├── problem_statement.md             # Official challenge specification
├── dataset/
│   └── output_json.md               # Output JSON field schema guide
└── code/
    ├── main.py                      # CLI entrypoint to generate output.csv and run evaluation
    ├── README.md                    # Solution documentation and reproduction instructions
    ├── requirements.txt             # Python dependencies
    ├── .env.example                 # Environment template (no credentials)
    ├── src/
    │   ├── config.py                # Settings, paths, and model pricing config
    │   ├── schemas.py               # Pydantic models and compact JSON serializer
    │   ├── db.py                    # Read-only SQLite + brief loader with as_of cutoff
    │   ├── metrics.py               # Deterministic primary/secondary metrics, A/B & video stats
    │   ├── optimizer.py             # Budget allocation optimizer and policy verifier
    │   ├── media_inspector.py       # Batched multimodal creative inspector and cache
    │   ├── llm_client.py            # OpenRouter client with retries, <think> strip, cost ledger
    │   ├── trace_logger.py          # Per-case JSONL execution trace writer
    │   └── agent.py                 # Neuro-Symbolic Hybrid Agent, batching, and repair loop
    ├── evaluation/
    │   ├── main.py                  # Independent Evidence/Reasoning/Decision auditor
    │   ├── evaluation.md            # 500-case per-case audit verdicts
    │   └── usage_report.md          # Token usage and cost analysis report
    └── tests/
        ├── run_tests.py             # Standard unittest runner
        ├── test_deterministic.py    # 37-sample & edge-case tests
        └── test_output_contract.py  # Output CSV format & JSON array contract tests
```

---

## Setup & Usage

*(Note: Place the challenge `dataset/` folder at the repository root before running.)*

```bash
# 1. Create virtual environment and install dependencies
python -m venv .venv
# Activate .venv, then:
pip install -r code/requirements.txt

# 2. Configure OpenRouter credentials
cp code/.env.example code/.env
# Set OPENROUTER_API_KEY in code/.env

# 3. Run unit & contract tests
python code/tests/run_tests.py

# 4. Run full 500-case pipeline + independent evaluator
python code/main.py --batch-size 15 --skip-media --fallback-on-429 --run-eval
```

See [`code/README.md`](code/README.md) for detailed evaluator, comparison, and reproducibility notes.
