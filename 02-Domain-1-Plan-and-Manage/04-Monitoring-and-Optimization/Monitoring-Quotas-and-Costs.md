# Monitoring, Quotas, Scaling, & Cost Optimization (Objectives D1.3.01 – D1.3.13)

**Domain:** 1 — Plan and manage an Azure AI solution (25–30%)  
**Subdomain:** 1.3 Manage, monitor, and secure AI systems  
**Objectives Covered:** `D1.3.01` – `D1.3.13` (13 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Production AI systems fail in ways traditional web apps do not: **token rate-limit throttling (`429`)**, **silent model drift**, **degrading RAG grounding quality**, **stale search indexes**, and **runaway agent token loops**. Exam AI-103 tests how you monitor, scale, and optimize both **model/agent workloads** and **Azure AI Search retrieval health**.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Manage **model quotas**, **rate limits (TPM/RPM)**, **token limits**, and **scaling** (`D1.3.01`–`D1.3.04`).
- Monitor and optimize **model and agent workload costs** (`D1.3.05`, `D1.3.06`).
- Monitor **model performance**, **model drift**, **safety events**, and **grounding quality** (`D1.3.07`–`D1.3.10`).
- Monitor **data ingestion quality**, **search index health**, and **search relevance** (`D1.3.11`–`D1.3.13`).

---

## 3. Prerequisites

- [Deployment Options & CI/CD](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/03-Deployment-and-CICD/Deployment-and-CICD.md)

---

## 4. Detailed Conceptual Explanation

### Quotas, Rate Limits, & Scaling (`D1.3.01`–`D1.3.04`)
- **Quota:** Subscription + region limit on total Tokens Per Minute (TPM) or PTUs per model.
- **Rate Limits:** Enforced per deployment via **TPM** (Tokens Per Minute) and **RPM** (Requests Per Minute, typically proportional to TPM). Exceeding either returns `HTTP 429` with a `Retry-After` header.
- **Scaling:** Increase deployment TPM slider, use `Global Standard` / `Data Zone Standard`, deploy across multiple regions behind **Azure API Management (APIM)**, or provision **PTUs** with Standard spillover.

### Cost Management (`D1.3.05`, `D1.3.06`)
- **Model Costs:** Driven by input tokens, output tokens (3–4× pricier), prompt caching hits, and PTU reservations.
- **Agent Costs:** Multiply quickly due to **multi-turn history accumulation**, **multi-step tool loops**, and **multi-agent handoffs**. Mitigate with `max_steps`, history summarization/windowing, and SLM routing.

### Continuous Monitoring & Drift (`D1.3.07`–`D1.3.10`)
- **Model Performance:** Latency (Time-to-First-Token / TTFT, total latency), error rates (`429`, `5xx`), token consumption.
- **Model / Data Drift:** Shifts in user query topics, language, or response quality over time (even when model weights are static, user behavior and retrieved documents drift!). Detect via scheduled **Foundry continuous evaluations** on production samples.
- **Safety Event Monitoring:** Track content-filter triggers (Hate, Violence, Self-Harm, Sexual, Prompt Shields) in Azure Monitor / Log Analytics.
- **Grounding Quality Monitoring:** Continuously evaluate sampled RAG responses for **Groundedness** and **Relevance**.

### Search & Ingestion Health (`D1.3.11`–`D1.3.13`)
- **Data Ingestion Quality:** Monitor Azure AI Search **Indexer execution history** for failed documents, OCR warnings, or empty chunks.
- **Search Index Health:** Track document count, storage utilization (SKU limits), query latency, and search QPS throttling (`503`).
- **Search Relevance Evaluation:** Measure retrieval precision/recall/NDCG@k on golden query sets—especially after changing chunking or embedding models.

---

## 5. Technical Internals: Observability & Alerting Pipeline

```mermaid
flowchart LR
  App["Python App / Agent"] --> APIM["APIM AI Gateway"]
  APIM --> Foundry["Microsoft Foundry"]
  APIM --> Search["Azure AI Search"]
  Foundry --> Mon["Azure Monitor &<br/>Application Insights"]
  Search --> Mon
  Mon --> Dash["Metrics: TPM, 429s, TTFT,<br/>Safety Events, Indexer Errors"]
  Mon --> Eval["Continuous Evaluation<br/>(Groundedness, Relevance, Drift)"]
  Eval --> Alert["Azure Monitor Alerts &<br/>Cost Budgets"]
```

---

## 6. Architecture Diagram: Multi-Region Scaling & Spillover

```mermaid
flowchart TD
  Client["Client Traffic"] --> APIM["Azure API Management<br/>(Load Balancer + Circuit Breaker)"]
  APIM -->|Primary| PTU["Region A: PTU Deployment<br/>(Guaranteed Latency)"]
  APIM -->|On 429 / Burst Spillover| Std1["Region B: Global Standard"]
  APIM -->|Fallback| Std2["Region C: Data Zone Standard"]
```

---

## 7. Azure Services Involved

- **Microsoft Foundry** (Quota management, continuous evaluation, safety metrics)
- **Azure Monitor / Log Analytics / Application Insights** (Telemetry, KQL queries, alerts)
- **Azure API Management** (Token rate limiting, multi-region load balancing)
- **Azure AI Search** (Indexer status, service metrics, semantic ranker)
- **Azure Cost Management** (Budgets & anomaly alerts)

---

## 8. Real-World Examples

- **Preventing `429` Outages:** An APIM policy routes 80% steady traffic to a PTU deployment and automatically spills bursts over `429` to a `Global Standard` deployment.
- **Catching Silent RAG Failure:** Indexer monitoring alerts when a PDF schema change causes 200 documents to fail ingestion with 0 extracted text chunks.

---

## 9. Python Implementation

See [Lab 02: Foundry Model Deployment](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-02-Foundry-Model-Deployment/README.md) for TPM/PTU capacity estimation and [Lab 12](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-12-Evaluation-and-Monitoring/) (Batch 3) for OpenTelemetry tracing. Below is a local-only **Token & Cost Estimator** for agent loops:

```python
def estimate_agent_run_cost(
    turns: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    input_cost_per_1m: float = 0.15,
    output_cost_per_1m: float = 0.60,
) -> dict[str, float]:
    # Each turn re-sends growing conversation history
    total_in = sum(avg_prompt_tokens + (i * avg_completion_tokens) for i in range(turns))
    total_out = turns * avg_completion_tokens
    cost = (total_in / 1_000_000) * input_cost_per_1m + (total_out / 1_000_000) * output_cost_per_1m
    return {"total_input_tokens": total_in, "total_output_tokens": total_out, "estimated_usd": round(cost, 6)}

if __name__ == "__main__":
    print("3-turn agent:", estimate_agent_run_cost(3, 1200, 300))
    print("12-turn agent:", estimate_agent_run_cost(12, 1200, 300))
```

---

## 10. Azure Portal Implementation

- **Quotas:** Microsoft Foundry → **Management center → Quotas** (view/request TPM increases per region).
- **Search Health:** Azure AI Search → **Indexers → Execution History** (warnings/errors) and **Monitoring → Metrics** (`SearchLatency`, `ThrottledSearchQueriesPercentage`).

---

## 11. SDK/API Examples

Respect `Retry-After` headers on `429` responses; Azure OpenAI/Foundry Python clients support `max_retries` configuration out of the box.

---

## 12. Security and Cost Considerations

- **Prompt Caching:** Keep static system prompts and few-shot examples at the *start* of messages to maximize automatic prompt-cache discounts.
- **Retention & Privacy:** Configure Log Analytics retention and mask PII before logging full prompt/completion payloads.

---

## 13. Comparison with Related Technologies

| Metric / Signal | What It Detects | Tool |
|---|---|---|
| **`429` Rate / TPM Utilization** | Capacity exhaustion | Azure Monitor / APIM |
| **Groundedness & Relevance** | Hallucinations & drift | Foundry Continuous Evaluation |
| **Indexer Execution Errors** | Broken ingestion / OCR | Azure AI Search Indexer History |
| **Safety Filter Triggers** | Abuse / Prompt injection spikes | Foundry Safety Metrics / Log Analytics |

---

## 14. Common Mistakes

- Ignoring `Retry-After` and hammering a `429` endpoint in a tight loop (prolongs throttling).
- Monitoring only HTTP `200 OK` status codes—a RAG app can return `200 OK` while hallucinating 40% of answers!
- Letting agent conversation history grow unbounded across 30+ turns.

---

## 15. Troubleshooting

- **Frequent `429`s below TPM limit:** Check **RPM** limits or bursty traffic spikes within a single 10-second window; smooth with queuing or APIM spillover.
- **Search relevance dropped after update:** Verify indexer completed cleanly, check if chunking/embedding model changed, and re-run relevance evaluation.

---

## 16. Examination Preparation

- *"App returns HTTP 429 during peak"* → Increase TPM quota / PTU + APIM load balancing + exponential backoff respecting `Retry-After`.
- *"Users report answers are no longer accurate after 3 months"* → Model/data drift → continuous evaluation (groundedness/relevance) + search index health check.
- *"Agent costs 5× more than single-turn chat"* → Multi-turn history re-transmission + tool loops → cap steps, trim/summarize history, route simple steps to SLMs.

---

## 17. Practice Questions

### Beginner (5)
1. **Which HTTP status code indicates your Foundry deployment exceeded its TPM or RPM rate limit?**
   - A) `200 OK`
   - B) `429 Too Many Requests`
   - C) `404 Not Found`
   - D) `301 Moved Permanently`
2. **What does TPM stand for in Foundry quotas?**
   - A) Tasks Per Month
   - B) Tokens Per Minute
   - C) Threads Per Machine
   - D) Tables Per Model
3. **Where do you check if scanned PDFs failed during Azure AI Search ingestion?**
   - A) Indexer execution history / warnings
   - B) Azure Key Vault
   - C) `temperature` setting
   - D) Git commit log
4. **Why do multi-turn agents consume significantly more input tokens than single-turn calls?**
   - A) Each turn re-sends prior conversation history and tool results in the context
   - B) Agents double the price per token
   - C) Agents disable UTF-8
   - D) Agents cannot use SLMs
5. **Which Azure service collects metrics, logs, and alerts for Foundry and AI Search?**
   - A) Azure Monitor (with Log Analytics & Application Insights)
   - B) Azure DNS
   - C) Azure Bastion
   - D) Azure Translator

### Intermediate (5)
6. **Your app gets `429` errors even though average 1-hour usage is below quota. Why?**
   - A) Short sub-minute traffic bursts exceeded the per-minute TPM/RPM bucket
   - B) Python 3.14 is too fast
   - C) RBAC expired
   - D) Embeddings are too short
7. **How can you detect silent "model/data drift" in a production RAG app where HTTP status codes are all `200 OK`?**
   - A) Schedule continuous AI evaluations (groundedness, relevance, coherence) on sampled production traces
   - B) Check CPU temperature
   - C) Increase `max_tokens`
   - D) Disable logging
8. **Your Azure AI Search index storage is at 98% capacity and queries are throttling (`503`). What should you do?**
   - A) Scale up the Search service tier/partitions/replicas or prune stale documents
   - B) Lower `temperature`
   - C) Switch to `DefaultAzureCredential`
   - D) Add more system prompts
9. **Which HTTP header should your retry logic inspect on a `429` response?**
   - A) `Retry-After`
   - B) `Content-Type`
   - C) `User-Agent`
   - D) `ETag`
10. **How do you reduce agent workload costs without degrading complex reasoning?**
    - A) Summarize/window old conversation turns, cap max tool iterations, and route simple steps to an SLM
    - B) Remove all system instructions
    - C) Set `temperature=2.0`
    - D) Disable search indexes

### Advanced Scenario-Based (5)
11. **An enterprise runs a PTU deployment in `eastus2` sized for normal load, but end-of-quarter traffic causes `429` bursts. They want guaranteed baseline latency without paying 24/7 for peak PTUs. What should you configure?**
    - A) APIM AI Gateway with PTU as primary and a pay-as-you-go `Global Standard` / `Data Zone Standard` deployment as automatic `429` spillover
    - B) Purchase 10× more PTUs year-round
    - C) Drop excess user requests immediately
    - D) Disable content safety
12. **Over 6 months, RAG user satisfaction drops even though the LLM version is pinned. Search metrics show zero errors. What is the most likely issue and how do you verify it?**
    - A) Knowledge/data drift or stale index content; run search relevance evaluation (NDCG/recall) and groundedness evaluation on recent queries
    - B) The pinned model weights decayed
    - C) `DefaultAzureCredential` slowed down
    - D) Python `json` module changed
13. **Security notices a spike in `PromptShield` safety events from a single API consumer. Which monitoring setup enables rapid detection and mitigation?**
    - A) Log Analytics alerts on safety event spikes + APIM per-consumer subscription/token rate-limiting and blocking
    - B) Turn off safety filters
    - C) Increase `max_tokens`
    - D) Delete the search index
14. **A document ingestion pipeline silently indexes 500 scanned PDFs as empty records. Which two checks catch this?**
    - A) Monitor Indexer execution warnings/document extraction counts + run data-ingestion quality validation (checking chunk count/non-empty content)
    - B) Check only HTTP 200 on the upload API
    - C) Tune `top_p`
    - D) Switch to TTS
15. **Your team wants to cut input token costs by 40% on a high-volume extraction app with a 3,000-token system prompt + examples. What helps?**
    - A) Keep the static prefix identical at the start of every request (leveraging prompt caching) and evaluate whether a fine-tuned SLM can replace the long few-shot prompt
    - B) Randomize the system prompt wording on every call
    - C) Increase `temperature`
    - D) Disable `max_tokens`

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **B** — `429 Too Many Requests` signals rate-limit throttling.
2. **B** — Tokens Per Minute.
3. **A** — Indexer execution history surfaces document-level errors and warnings.
4. **A** — Re-sending growing history + tool outputs multiplies input tokens.
5. **A** — Azure Monitor / Log Analytics / App Insights.
6. **A** — Rate limits are enforced on short windows (minute/second bursts), not hourly averages.
7. **A** — Continuous evaluation catches quality/groundedness degradation despite `200 OK`.
8. **A** — Partitions scale storage/indexing; replicas scale query QPS.
9. **A** — `Retry-After` specifies the backoff wait duration.
10. **A** — History trimming + step caps + SLM routing directly control agent token spend.
11. **A** — PTU primary + Standard spillover handles peaks without over-provisioning PTUs.
12. **A** — Evaluate search relevance and groundedness to diagnose data/retrieval drift.
13. **A** — Safety event alerting + APIM consumer throttling isolate abusive callers.
14. **A** — Indexer warnings + content-length/chunk validation catch silent OCR failures.
15. **A** — Static prefixes enable prompt caching; fine-tuned SLMs eliminate long few-shot prompts.

</details>

---

## 18. Official Microsoft References

- [Manage Azure OpenAI / Foundry Quotas](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/quota)
- [Monitor Microsoft Foundry & Azure AI Search](https://learn.microsoft.com/en-us/azure/search/monitor-azure-cognitive-search)

---

## 19. Revision Summary

- **`429` Handling:** Respect `Retry-After`, backoff + jitter, APIM spillover, and TPM/PTU sizing.
- **Cost Control:** Cap agent steps, trim history, route simple tasks to SLMs, leverage prompt caching.
- **Health:** Monitor **safety events**, **groundedness/relevance drift**, and **AI Search indexer/index health**.
