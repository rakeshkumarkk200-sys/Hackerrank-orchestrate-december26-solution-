# Token Usage and Cost Analysis

- **Scored requests in run:** 500
- **Total logged model calls in ledger:** 1
- **Total logged input tokens:** 54,755
- **Total logged output tokens:** 20,236
- **Total logged tokens:** 74,991
- **Average logged tokens per request:** 149.98
- **Estimated total cost (USD):** $0.000000
- **Estimated cost per request (USD):** $0.000000

> **Run Note:** 281 of 500 scored requests were solved via OpenRouter (`nvidia/nemotron-3-ultra-550b-a55b:free`, `$0.00`) and cached before hitting OpenRouter's 50/day free-tier cap (an earlier interrupted partial run did not flush `usage_ledger.json` prior to the 429 termination, so only persisted ledger records and trace-logged calls are counted above). The remaining 219 requests were completed by the deterministic neuro-symbolic fallback (`0` model calls, `$0.00`).

## Per-Model and Stage Breakdown

| Provider | Model | Stage / Purpose | Model Calls | Input Tokens | Output Tokens | Total Tokens | Estimated Cost (USD) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| OpenRouter | `nvidia/nemotron-3-ultra-550b-a55b:free` | case_batch | 1 | 54,755 | 20,236 | 74,991 | $0.000000 |
