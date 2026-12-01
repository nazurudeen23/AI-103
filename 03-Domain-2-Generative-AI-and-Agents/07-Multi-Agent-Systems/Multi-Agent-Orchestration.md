# Multi-Agent Orchestration & Hybrid Systems (Objectives D2.2.16 – D2.2.18, D2.3.13 – D2.3.16)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomains:** 2.2 & 2.3  
**Objectives Covered:** `D2.2.16`–`D2.2.18`, `D2.3.13`–`D2.3.16` (7 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Complex enterprise workflows often span multiple domains (e.g., Research + Legal Compliance + Customer Communication) and mix probabilistic LLMs with deterministic business rules. AI-103 tests **multi-agent orchestration**, **autonomous vs. semiautonomous workflows**, **model/workflow orchestration**, **coordinating multiple models**, and **hybrid LLM + conventional rules engines**.

## 2. Learning Objectives
- Implement **multi-agent orchestration** (supervisor/router, sequential, parallel fan-out, group chat/handoff) (`D2.2.16`).
- Design **autonomous** vs. **semiautonomous** workflows (`D2.2.17`, `D2.2.18`).
- Implement **model orchestration**, **workflow orchestration**, and **multiple model coordination** (`D2.3.13`–`D2.3.15`).
- Combine **hybrid LLM and conventional rules engines** (`D2.3.16`).

## 3. Prerequisites
- [Foundry Agents & Memory](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/05-Agents/Foundry-Agents-and-Memory.md)

## 4. Detailed Conceptual Explanation
- **Multi-Agent Patterns (`D2.2.16`):**
  - *Supervisor / Router:* One orchestrator agent delegates subtasks to specialized worker agents (e.g., Billing Agent, Tech Agent).
  - *Sequential Pipeline:* Agent A (Extract) → Agent B (Analyze) → Agent C (Review).
  - *Parallel Fan-Out / Gather:* Run 3 specialist agents concurrently and synthesize.
- **Autonomous vs. Semiautonomous (`D2.2.17`, `D2.2.18`):**
  - *Autonomous:* Executes end-to-end without human intervention (safe for read-only/internal triage).
  - *Semiautonomous:* Pauses for human review/approval at defined checkpoints (financial, legal, external comms).
- **Coordinating Multiple Models (`D2.3.13`–`D2.3.15`):** Use an SLM (Phi-4 / mini) for routing/guardrails, a reasoning LLM for planning, and a multimodal model for image inspection.
- **Hybrid LLM + Rules Engine (`D2.3.16`):** Use the LLM to extract structured fields from messy text, then pass those fields to a **deterministic rules engine** (Python / Azure Functions / Policy engine) for exact math, eligibility, and compliance gates—never ask an LLM to do mission-critical arithmetic or policy enforcement alone!

## 5. Technical Internals
```mermaid
flowchart TD
  In["Unstructured Claim"] --> SLM["Router SLM<br/>(Classify Type)"]
  SLM --> Ext["Extraction Agent<br/>(Structured JSON)"]
  Ext --> Rules["Deterministic Rules Engine<br/>(Exact Thresholds & Eligibility)"]
  Rules -->|Auto-Eligible| Auto["Autonomous Approval"]
  Rules -->|Borderline / High Value| HITL["Semiautonomous: Human Review"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry Agent Service** & **Microsoft Agent Framework**
- **Azure Functions / Durable Functions** (Deterministic rules & durable workflow orchestration)

## 8. Real-World Examples
- **Insurance Underwriting:** LLM extracts medical/property facts from PDFs; a deterministic Python rules engine computes exact risk scores and eligibility; high-risk cases route to a human underwriter.

## 9. Python Implementation
See [Lab 07: Multi-Agent Orchestration](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-07-Multi-Agent/README.md) for the complete executable supervisor + specialist + deterministic rules engine project.

## 10. Azure Portal Implementation
Configure connected/child agents in **Microsoft Foundry Agents** or orchestrate via **Microsoft Agent Framework** hosted on Container Apps.

## 11. SDK/API Examples
Use `asyncio.gather()` for parallel specialist calls and deterministic Python `if/else` or decision tables for the rules engine layer.

## 12. Security and Cost Considerations
- Every agent handoff adds latency and tokens—only split into multiple agents when tool counts, permissions, or personas truly require isolation.

## 13. Comparison with Related Technologies
| Pattern | Best For | Avoid When |
|---|---|---|
| **Single Agent** | < 10 tools, single persona | Distinct RBAC scopes or conflicting instructions |
| **Multi-Agent** | Specialized roles, isolated permissions | Simple Q&A (unnecessary latency/cost) |
| **Hybrid LLM + Rules** | Regulated math, pricing, eligibility | Purely open-ended creative writing |

## 14. Common Mistakes
- Letting an LLM compute loan interest or discount eligibility purely in natural language instead of a deterministic rules engine.
- Creating circular agent handoffs without a max-handoff counter.

## 15. Troubleshooting
- **Infinite ping-pong between Agent A and Agent B:** Enforce a strict `max_handoffs` limit and a central Supervisor/Router.

## 16. Examination Preparation
- *"Exact compliance thresholds + unstructured text input"* → **Hybrid LLM + deterministic rules engine**.
- *"Optimize cost across pipeline"* → **Multiple model coordination** (SLM router + LLM reasoner).

## 17. Practice Questions
### Beginner (5)
1. Why combine an LLM with a conventional rules engine? A) LLM handles unstructured text; rules engine guarantees exact deterministic math/policy logic B) Rules engines generate images C) LLMs cannot read JSON D) To disable RBAC
2. What is a semiautonomous workflow? A) An agentic workflow that pauses for human approval at key checkpoints B) A script with no AI C) An infinite loop D) Local `.venv`
3. In a Supervisor multi-agent pattern, what does the Supervisor do? A) Routes subtasks to specialized agents and synthesizes results B) Stores passwords C) Replaces Azure AI Search D) Disables logging
4. How do you coordinate multiple models to save cost? A) Use an SLM for simple routing/classification and a larger LLM only for complex reasoning B) Run the largest LLM on every step C) Set `temperature=2.0` D) Remove prompts
5. What prevents infinite handoffs between agents? A) A `max_handoffs` / `max_turns` limit B) Higher `top_p` C) Larger context window D) Disabling tracing
### Intermediate (5)
6. When should you use an autonomous workflow instead of a semiautonomous one? A) For low-risk, reversible, or read-only tasks like internal ticket tagging B) For wire transfers C) For deleting production DBs D) Never
7. Two specialist agents (Legal and Finance) need to review a draft independently. How do you minimize total latency? A) Run both agents concurrently (parallel fan-out) with `asyncio.gather()` B) Run sequentially twice C) Lower `max_tokens` to 10 D) Merge into 1 prompt with `temperature=1.5`
8. Why isolate HR and Finance tools into separate agents with separate identities? A) Least-privilege security: each agent only accesses its own domain's tools/data B) To double token usage C) Because Python requires it D) To avoid schemas
9. An LLM miscalculates tax rates 4% of the time in a billing workflow. What is the fix? A) Have the LLM extract line items as JSON and pass them to a deterministic Python/rules-engine calculator tool B) Fine-tune on multiplication tables C) Increase `temperature` D) Use `top_p=0.5`
10. What is the main downside of over-using multi-agent orchestration for simple tasks? A) Higher latency, token cost, and debugging complexity B) Better accuracy always C) Zero cost D) Faster than 1 call
### Advanced Scenario-Based (5)
11. A mortgage pre-approval app ingests messy PDF paystubs and must apply strict federal debt-to-income (DTI) ratio rules. Which architecture is best? A) Multimodal/Document extraction → LLM/CU extracts structured income/debt JSON → Deterministic rules engine computes DTI & eligibility → Semiautonomous human underwriter sign-off B) Pure LLM prompt deciding approval C) Fine-tuned SLM doing math in prose D) Keyword search only
12. Your multi-agent system uses GPT-4o for intent detection, spam filtering, planning, and final synthesis, costing $8,000/month. How do you cut costs by >60% without losing quality? A) Coordinate multiple models: route spam/intent to an SLM (Phi-4 / mini), keep GPT-4o only for complex planning/synthesis B) Turn off logging C) Reduce `max_tokens` to 20 D) Remove system prompts
13. Agent A keeps handing back to Agent B in a cycle. How do you fix the orchestration? A) Add a stateful Supervisor/DAG orchestrator with explicit `max_handoffs`, visited-state tracking, and a deterministic fallback B) Increase `temperature` C) Add Agent C D) Disable timeouts
14. An enterprise wants autonomous night-time log triage that creates Jira tickets for anomalies, but never restarts production servers without an engineer. How do you model this? A) Autonomous workflow for read + Jira creation; semiautonomous HITL approval gate for server-restart tool B) Full autonomous restart C) Manual-only triage D) Disable Jira tool
15. How do you test a hybrid LLM + rules engine pipeline in CI/CD? A) Unit test the deterministic rules engine 100% offline + run golden dataset evaluations on the LLM extraction/routing layer B) Only test in Prod C) Skip rules-engine tests D) Check HTTP 200 only

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Multi-Agent Orchestration Patterns — Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

## 19. Revision Summary
- **Multi-Agent:** Supervisor, Sequential, Parallel Fan-Out — always cap `max_handoffs`.
- **Hybrid LLM + Rules Engine:** LLM parses unstructured input; deterministic code enforces math and policy.
- **Model Coordination:** SLM for routing/classification + LLM for complex reasoning.
