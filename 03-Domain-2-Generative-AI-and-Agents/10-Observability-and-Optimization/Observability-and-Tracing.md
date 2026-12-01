# Observability, Distributed Tracing, & Token Analytics (Objectives D2.2.22, D2.3.08 – D2.3.12)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomains:** 2.2 & 2.3  
**Objectives Covered:** `D2.2.22`, `D2.3.08`–`D2.3.12` (6 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
When a multi-step RAG or agentic request takes 9 seconds or fails silently, standard HTTP logs aren't enough. You need **OpenTelemetry distributed tracing**, **token analytics**, **safety signal monitoring**, and **latency breakdown** across retrieval, tool calls, and LLM inference—connected to **Microsoft Foundry Tracing** and **Azure Application Insights**.

## 2. Learning Objectives
- Monitor **agents** and implement **observability** (`D2.2.22`, `D2.3.08`).
- Configure **distributed tracing** with OpenTelemetry (`D2.3.09`).
- Analyze **token analytics**, **safety signals**, and **latency breakdown** (`D2.3.10`–`D2.3.12`).

## 3. Prerequisites
- [Monitoring, Quotas, & Costs](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/04-Monitoring-and-Optimization/Monitoring-Quotas-and-Costs.md)

## 4. Detailed Conceptual Explanation
- **Distributed Tracing (`D2.3.09`):** One `trace_id` spans the entire user request, with child spans for: `retrieve_chunks` (AI Search), `llm_call_1` (planning), `tool_execute` (API), and `llm_call_2` (synthesis).
- **GenAI Semantic Conventions (OpenTelemetry):** Standard attributes record `gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`.
- **Latency Breakdown (`D2.3.12`):** Separate **Time-to-First-Token (TTFT)**, streaming generation time, Search latency, and external tool API latency to pinpoint bottlenecks.
- **Token Analytics & Safety Signals (`D2.3.10`, `D2.3.11`):** Track input/output token ratios, prompt-cache hit rates, and `content_filter` / `PromptShield` trigger rates per endpoint/user.

## 5. Technical Internals
```mermaid
flowchart LR
  Req["User Request (trace_id=abc)"] --> Span1["Span 1: AI Search (120ms)"]
  Span1 --> Span2["Span 2: LLM Plan (TTFT 350ms, 900ms)"]
  Span2 --> Span3["Span 3: Tool API (450ms)"]
  Span3 --> Span4["Span 4: LLM Synthesis (800ms)"]
  Span4 --> OTel["OpenTelemetry Exporter"]
  OTel --> AppIns["Azure Application Insights /<br/>Foundry Tracing"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry Tracing** + **Azure Application Insights / Azure Monitor**
- **OpenTelemetry Python SDK** (`opentelemetry-sdk`, `azure-monitor-opentelemetry`)

## 8. Real-World Examples
- Tracing reveals that 65% of a 6-second agent response is spent in an unindexed external SQL tool rather than the LLM!

## 9. Python Implementation
See [Lab 12: Evaluation & Monitoring](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-12-Evaluation-and-Monitoring/README.md) for executable OpenTelemetry-style span/latency/token analytics.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Tracing**: connect an **Application Insights** resource and inspect end-to-end agent waterfalls, token counts, and tool payloads.

## 11. SDK/API Examples
Enable tracing with `configure_azure_monitor(connection_string=...)` and `AIInferenceInstrumentor().instrument()` / OpenAI instrumentor.

## 12. Security and Cost Considerations
- **Content Recording Toggle:** Be careful when enabling full prompt/completion payload logging in traces if inputs contain PII/PHI; redact or restrict Log Analytics RBAC.

## 13. Comparison with Related Technologies
| Telemetry Type | Answers |
|---|---|
| **Metrics** | *How many* `429`s, total tokens/min, P95 latency? |
| **Distributed Traces** | *Where* did a specific slow/failed agent request spend time? |
| **Logs / Safety Events** | *What* exact error or safety filter triggered? |

## 14. Common Mistakes
- Logging full unredacted PII prompts in `INFO` logs.
- Measuring only total end-to-end duration without child spans for Search vs. Tools vs. LLM.

## 15. Troubleshooting
- **Traces not appearing in Foundry:** Verify `APPLICATIONINSIGHTS_CONNECTION_STRING` is set and the Foundry Project has an App Insights connection linked.

## 16. Examination Preparation
- *"Pinpoint which step in a multi-step agent causes high latency"* → **OpenTelemetry distributed tracing** with child spans.
- *"Improve perceived responsiveness for chat"* → **Streaming (`stream=True`)** to minimize Time-to-First-Token (TTFT).

## 17. Practice Questions
### Beginner (5)
1. Which open standard does Microsoft Foundry use for distributed AI tracing? A) OpenTelemetry B) FTP C) POP3 D) SOAP
2. Which Azure service stores Foundry distributed traces? A) Application Insights / Azure Monitor B) Azure Key Vault C) Azure DNS D) Azure Bastion
3. What does TTFT stand for? A) Time-to-First-Token B) Total Tokens For Training C) Text-To-File Transfer D) Thread Time Fast Track
4. Why enable streaming (`stream=True`) in chat apps? A) Reduces perceived latency (TTFT) by showing tokens as they generate B) Reduces total tokens C) Disables RBAC D) Skips safety filters
5. What do child spans in a trace show? A) Exact duration and metadata of each sub-step (Search, Tool, LLM) B) Only billing invoices C) Python version D) Git history
### Intermediate (5)
6. Users complain the chat agent feels slow (8s). Total LLM time is 1.5s, Search is 0.2s, and an external CRM tool takes 6.3s. How did you discover this? A) Latency breakdown via OpenTelemetry distributed tracing spans B) Guessing C) Increasing `temperature` D) Checking `pip list`
7. Why track `input_tokens` vs. `output_tokens` separately in token analytics? A) Output tokens cost 3–4× more and drive generation latency B) They are billed identically C) Input tokens are free always D) Output tokens are never logged
8. What privacy risk exists when enabling full prompt/completion capture in OpenTelemetry traces? A) PII/sensitive user data may be persisted in Log Analytics unless redacted or access-controlled B) Increases `temperature` C) Causes `429` D) Breaks JSON
9. How do you monitor safety filter triggers across 10 microservices? A) Centralized safety-signal telemetry in Log Analytics + Azure Monitor alert rules B) Local `print()` C) Disabling filters D) Checking `.env`
10. What does a sudden jump in `output_tokens` per request indicate? A) Prompt regression, verbose formatting, or runaway agent/reflection loops B) Faster network C) Lower cost D) Better RBAC
### Advanced Scenario-Based (5)
11. An agent calls 3 tools and 2 LLM turns per user query. P95 latency jumped from 2.5s to 11s overnight. What is your fastest diagnostic workflow? A) Query Application Insights / Foundry Tracing by P95 duration, inspect child-span latency breakdown to isolate whether Search, a specific Tool API, or LLM TTFT degraded B) Redeploy everything blindly C) Raise `max_tokens` D) Switch to SLM
12. Token analytics show average `input_tokens` per conversation growing from 1,000 on turn 1 to 28,000 on turn 15. What does this tell you? A) Unbounded conversation history and large tool outputs are being re-sent every turn; add history summarization/trimming B) Output tokens are too short C) Embeddings broke D) Private Endpoint failed
13. You enable OpenTelemetry tracing, and traces appear for your FastAPI routes, but LLM token counts and prompts are missing. What did you forget? A) Instrumenting the AI/OpenAI SDK (`AIInferenceInstrumentor` / OpenAI instrumentor) in addition to HTTP tracing B) Setting `temperature=0` C) Adding `max_tokens` D) Creating a Key Vault
14. A healthcare app requires full latency/token observability without storing raw patient text in Application Insights. How do you configure tracing? A) Enable OTel metrics/spans for latency, status, and token counts while disabling content/payload recording (`AZURE_TRACING_GEN_AI_CONTENT_RECORDING_ENABLED=false`) B) Turn off all monitoring C) Log to public Blob D) Use `print()`
15. Safety signal analytics show a 10× spike in `indirect_attack` detections after connecting a new web-scraping tool. What should you do? A) Keep Prompt Shields active, quarantine/sanitize scraped web content, and alert security/engineering on the source URLs B) Disable Prompt Shields C) Increase `top_p` D) Remove tracing

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Tracing & Observability in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/trace-application)

## 19. Revision Summary
- **OpenTelemetry + Application Insights** = end-to-end spans across Search, Tools, and LLMs.
- Track **TTFT, latency breakdown, token ratios, and safety signals**; disable raw content recording when PII/PHI must stay out of logs.
