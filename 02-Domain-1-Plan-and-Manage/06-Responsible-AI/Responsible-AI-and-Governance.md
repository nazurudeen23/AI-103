# Responsible AI & Agent Governance (Objectives D1.4.01 – D1.4.16)

**Domain:** 1 — Plan and manage an Azure AI solution (25–30%)  
**Subdomain:** 1.4 Implement responsible AI across generative AI and agentic systems  
**Objectives Covered:** `D1.4.01` – `D1.4.16` (16 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Microsoft AI-103 treats **Responsible AI (RAI)** as an engineering discipline—not a slide deck. You must configure **safety filters**, **guardrails (Prompt Shields, Groundedness Detection)**, **AI evaluators**, **trace logging & provenance metadata**, and **agent governance controls** (oversight modes, behavioral constraints, tool-access controls, and human approval workflows).

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Configure **safety filters**, **guardrails**, **risk detection**, and **content moderation** (`D1.4.01`–`D1.4.04`).
- Implement **RAI instrumentation**, **AI evaluators**, **safety evaluations**, and **explanation tooling** (`D1.4.05`–`D1.4.08`).
- Implement **trace logging**, **provenance metadata**, and **auditability** (`D1.4.09`–`D1.4.11`).
- Implement **approval workflows**, **agent oversight modes**, **behavioral constraints**, **tool-access controls**, and **human supervision** (`D1.4.12`–`D1.4.16`).

---

## 3. Prerequisites

- [Generative AI Engineering](file:///d:/research/AI-103/01-Foundations/Generative-AI/Generative-AI-Engineering.md) (`FND.03`)
- [Agent Engineering Fundamentals](file:///d:/research/AI-103/01-Foundations/Agent-Fundamentals/Agent-Fundamentals.md) (`FND.04`)

---

## 4. Detailed Conceptual Explanation

### Safety Filters, Guardrails, & Content Moderation (`D1.4.01`–`D1.4.04`)
- **Harm Categories:** Hate & Fairness, Sexual, Violence, Self-Harm—each configurable at severity thresholds (`Low`, `Medium`, `High`, or `Annotate Only`).
- **Prompt Shields:** Detects **Direct** (jailbreak) and **Indirect** (poisoned document/image) prompt injection.
- **Protected Material & Blocklists:** Prevents outputting copyrighted text/code and enforces custom organization blocklists (competitor names, internal codenames).
- **Groundedness Detection:** Flags ungrounded claims in RAG outputs before or after delivery.

### Evaluators, Instrumentation, & Explanation (`D1.4.05`–`D1.4.08`)
- **AI Evaluators (Foundry Evaluation SDK):**
  - *Safety Evaluators:* Violence, Hate/Unfairness, Sexual, Self-Harm, Protected Material, Indirect Attack.
  - *Quality Evaluators:* Groundedness, Relevance, Coherence, Fluency.
- **RAI Instrumentation & Explanation Tooling:** Capturing confidence/severity annotations, filter trigger reasons, and source citations so reviewers understand *why* a response was blocked or produced.

### Trace Logging, Provenance, & Auditability (`D1.4.09`–`D1.4.11`)
- **Trace Logging:** OpenTelemetry spans recording user ID, model version, prompt template version, tool calls, and safety filter decisions.
- **Provenance Metadata:** Recording *which* document IDs, chunk versions, and timestamps grounded an answer (essential for legal/medical/financial auditability).

### Agent Governance & Human Supervision (`D1.4.12`–`D1.4.16`)
- **Agent Oversight Modes:**
  - *Autonomous:* Read-only or low-risk actions run automatically within strict bounds.
  - *Semi-autonomous / Supervised:* Agent plans and drafts, but pauses at **Human-in-the-Loop (HITL) approval workflows** before executing high-impact tools (e.g., sending emails, issuing refunds, mutating DBs).
- **Behavioral Constraints & Tool-Access Controls:** Explicit allowlists of tools, parameter validation (e.g., max refund $\le \$100$), and RBAC scoping on the tool's identity.

---

## 5. Technical Internals: Responsible AI Defense-in-Depth

```mermaid
flowchart TD
  In["User Input / Retrieved Docs"] --> PS["1. Prompt Shields &<br/>Input Content Filter"]
  PS -->|Blocked| Audit1["Log Safety Event +<br/>Return Safe Refusal"]
  PS -->|Allowed| Agent["2. Agent / LLM<br/>(Behavioral Constraints +<br/>Tool-Access Controls)"]
  Agent -->|High-Risk Tool Call| HITL["3. Human Approval Workflow"]
  HITL -->|Approved| Exec["Execute Tool"]
  Exec --> Out["4. Output Content Filter &<br/>Groundedness Check"]
  Out --> Trace["5. Trace Log + Provenance Metadata<br/>(Document IDs, Model Version, User)"]
```

---

## 6. Architecture Diagram: Pre-Deployment vs. Production RAI

```mermaid
flowchart LR
  subgraph Pre["Pre-Deployment (CI/CD)"]
    Red["Red-Teaming &<br/>Adversarial Prompts"] --> Eval["Foundry Safety &<br/>Quality Evaluators"]
  end
  subgraph Prod["Production Runtime"]
    Guard["Runtime Guardrails<br/>(Filters + Prompt Shields)"] --> Mon["Safety Event Monitoring<br/>& Audit Logs"]
  end
  Pre --> Prod
```

---

## 7. Azure Services Involved

- **Microsoft Foundry Guardrails + Controls** (Azure AI Content Safety)
- **Microsoft Foundry Evaluation SDK** (`azure-ai-evaluation`)
- **Microsoft Foundry Agent Service** (Tool controls, approval flows)
- **Azure Monitor / Log Analytics / Application Insights** (Trace & audit logs)

---

## 8. Real-World Examples

- **Banking Support Agent:** Can read account balances autonomously, but any transfer or fee waiver $> \$50$ triggers a mandatory HITL approval workflow, logs provenance of the policy doc used, and runs Prompt Shields on uploaded dispute PDFs.

---

## 9. Python Implementation

See [Lab 13: Security & Governance](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-13-Security-and-Governance/README.md) (`src/guardrails_audit.py`) for an executable Python implementation of tool-access controls, approval gating, and provenance audit logging.

---

## 10. Azure Portal Implementation

In **Microsoft Foundry**:
1. Go to **Guardrails + Controls** → **Create content filter** → Configure input/output thresholds, **Prompt Shields**, and **Blocklists**.
2. Attach the custom filter to your model deployment.
3. Go to **Evaluation** → Run **Risk and safety evaluation** against your agent or endpoint.

---

## 11. SDK/API Examples

When a Foundry content filter triggers, the API returns an `HTTP 400` (`content_filter`) error or a `finish_reason="content_filter"` with `content_filter_results` detailing which category triggered (`hate`, `violence`, `jailbreak`, etc.).

---

## 12. Security and Cost Considerations

- **Annotate vs. Block:** In high-sensitivity apps, set filters to **Block**; in internal security research, **Annotate Only** may be approved to log without blocking.
- **Audit Log Protection:** Store provenance and audit logs in append-only/RBAC-restricted Log Analytics or immutable Blob Storage.

---

## 13. Comparison with Related Technologies

| Control | When It Runs | What It Prevents |
|---|---|---|
| **Safety Evaluators (CI/CD)** | Pre-deployment | Shipping unsafe prompts/models |
| **Content Filters & Prompt Shields** | Runtime (every call) | Harmful outputs & prompt injection |
| **Tool-Access Controls & HITL** | Runtime (tool execution) | Unauthorized/destructive agent actions |
| **Provenance & Trace Logs** | Post-call / Audit | Unexplained or non-auditable decisions |

---

## 14. Common Mistakes

- Disabling content filters in Production instead of tuning thresholds or using approved blocklists.
- Logging only the final answer without **provenance metadata** (which document chunks and model version were used).
- Giving an agent write/delete tools without HITL approval or parameter bounds.

---

## 15. Troubleshooting

- **Legitimate medical/security queries blocked:** Lower severity threshold from `Low` to `Medium` (or `High`) on specific categories after governance review, rather than disabling filters entirely.
- **Missing audit trail for compliance:** Ensure OpenTelemetry tracing is connected to Application Insights and provenance IDs are attached to each span.

---

## 16. Examination Preparation

- *"Detect indirect prompt injection in retrieved documents"* → **Prompt Shields**.
- *"Ensure high-risk agent actions require human sign-off"* → **Approval workflows / HITL oversight mode**.
- *"Prove which source document and model version produced a regulated answer"* → **Provenance metadata + Trace logging**.
- *"Test agent resilience against harmful prompts before release"* → **Safety evaluators / Red-teaming**.

---

## 17. Practice Questions

### Beginner (5)
1. **Which Foundry feature detects both direct jailbreaks and indirect prompt injections?**
   - A) Prompt Shields
   - B) Top-p sampling
   - C) Vector quantization
   - D) Azure DNS
2. **What are the four standard harm categories in Azure AI Content Safety filters?**
   - A) Hate, Sexual, Violence, Self-Harm
   - B) Latency, Cost, Quota, Region
   - C) JSON, YAML, CSV, XML
   - D) Python, C#, Java, Go
3. **What is provenance metadata in a RAG or agentic system?**
   - A) Tracking the source documents, model version, and timestamps behind a generated output
   - B) Increasing `max_tokens`
   - C) Compressing images
   - D) Deleting logs
4. **When should an agent use a Human-in-the-Loop (HITL) approval workflow?**
   - A) Before executing high-impact, irreversible, or sensitive external actions
   - B) Before reading any public FAQ
   - C) Never
   - D) Only when `temperature=0`
5. **What is the purpose of a custom blocklist?**
   - A) Block or flag specific organization-defined terms (e.g., internal codenames or prohibited phrases)
   - B) Block VNet traffic
   - C) Limit TPM quota
   - D) Replace RBAC

### Intermediate (5)
6. **What is the difference between `Annotate Only` and `Block` in a content filter?**
   - A) `Annotate Only` logs/flags the category without blocking the response; `Block` stops the content from being processed/returned
   - B) `Annotate Only` disables logging
   - C) `Block` increases temperature
   - D) No difference
7. **A legal compliance team requires full auditability of every AI-generated customer notice for 7 years. What must you log?**
   - A) Trace logs with user/session ID, prompt/model version, safety filter results, tool calls, and provenance metadata (retrieved doc IDs)
   - B) Only the HTTP 200 status code
   - C) Only `max_tokens`
   - D) Nothing—delete logs daily
8. **How do you enforce agent behavioral constraints beyond system prompt text?**
   - A) Combine system instructions with strict tool-access allowlists, parameter validation/bounds, runtime guardrails, and HITL gates
   - B) Set `temperature=1.0`
   - C) Use a larger context window
   - D) Disable tracing
9. **Which type of evaluation should run in CI/CD *before* deploying a new agent version?**
   - A) Automated safety and quality evaluations (including adversarial/red-teaming prompts)
   - B) Manual spot-check of 1 prompt in Prod
   - C) Checking `pip list`
   - D) Disabling Prompt Shields
10. **What does `finish_reason = "content_filter"` indicate in an API response?**
    - A) The output was truncated/blocked by a runtime safety filter
    - B) The model ran out of `max_tokens`
    - C) The tool call succeeded
    - D) RBAC failed

### Advanced Scenario-Based (5)
11. **A medical triage assistant's legitimate clinical descriptions are being blocked by default `Violence` filters. What is the responsible engineering fix?**
    - A) Tune the specific `Violence` filter threshold (e.g., to `Medium` or `High`) with governance sign-off while keeping other filters and Prompt Shields active
    - B) Turn off all content filters globally
    - C) Tell users to misspell medical terms
    - D) Switch to an embedding model
12. **An autonomous customer-service agent has a `refund_order(order_id, amount)` tool. You want refunds under $25 to auto-approve, while refunds $\ge \$25$ require a supervisor. How should you implement this?**
    - A) Enforce deterministic policy logic in the tool/orchestrator (not just the prompt): auto-execute $< \$25$, pause for HITL approval workflow when $\ge \$25$
    - B) Ask the LLM nicely in the system prompt to check $25
    - C) Disable the refund tool completely
    - D) Increase `top_p`
13. **An enterprise wants to ensure its RAG chatbot never outputs competitors' trademarked slogans or ungrounded claims. Which two controls address this?**
    - A) Custom Blocklist + Groundedness Detection / Evaluation
    - B) Higher `temperature` + `max_tokens`
    - C) Private Endpoints only
    - D) `DefaultAzureCredential` only
14. **During an audit, a regulator asks why an agent denied a loan pre-qualification. How does your architecture support explanation and auditability?**
    - A) Retrieve the trace log + provenance metadata (exact policy doc chunks, tool inputs/outputs, and explanation/reasoning summary) tied to the request ID
    - B) Expose raw private chain-of-thought tokens to the applicant
    - C) Re-run the prompt with `temperature=1.0` and guess
    - D) Say "the AI decided"
15. **A multi-agent system includes a `CodeExecutor` tool. Which tool-access controls are mandatory?**
    - A) Sandboxed execution environment, strict network egress block, least-privilege identity, and human approval or policy check before running untrusted code
    - B) Run `exec()` as `root` on the host VM
    - C) Store Azure keys in environment variables inside the sandbox
    - D) Disable logging

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **A** — Prompt Shields detects direct and indirect prompt injections.
2. **A** — Hate, Sexual, Violence, Self-Harm.
3. **A** — Provenance metadata records source docs, model versions, and timestamps.
4. **A** — HITL gates high-impact or irreversible actions.
5. **A** — Custom blocklists catch organization-specific prohibited terms.
6. **A** — `Annotate Only` logs without blocking; `Block` stops delivery.
7. **A** — Full auditability requires traces, safety results, and provenance metadata.
8. **A** — Code-enforced tool allowlists, parameter bounds, guardrails, and HITL enforce constraints reliably.
9. **A** — Pre-deployment safety + quality evals catch regressions before Prod.
10. **A** — `finish_reason="content_filter"` means a safety filter intervened.
11. **A** — Calibrate the specific category threshold rather than disabling all safety controls.
12. **A** — Deterministic code-level policy + HITL gate guarantees the $25 threshold.
13. **A** — Blocklists catch specific terms; Groundedness checks catch ungrounded claims.
14. **A** — Trace logs + provenance metadata provide auditable, compliant explanations.
15. **A** — Sandboxing + no egress + least privilege + approval controls secure code execution.

</details>

---

## 18. Official Microsoft References

- [Guardrails and Controls (Content Filtering) in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/content-filtering)
- [Evaluate Generative AI Apps with Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-approach-gen-ai)

---

## 19. Revision Summary

- **Runtime Guardrails:** Harm filters, **Prompt Shields** (direct/indirect injection), **Blocklists**, **Groundedness**.
- **Pre-Deployment:** Safety + Quality evaluators (`azure-ai-evaluation`) in CI/CD.
- **Agent Governance:** Tool allowlists, deterministic bounds, **HITL approval**, **trace logging + provenance metadata**.
