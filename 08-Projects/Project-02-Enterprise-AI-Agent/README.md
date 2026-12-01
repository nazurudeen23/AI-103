# Project 02: Enterprise AI Agent with Tools, Memory, & HITL

**Objectives Integrated:** `D1.1.09`, `D1.1.12`–`D1.1.13`, `D1.2.02`, `D1.4.12`–`D1.4.16`, `D2.2.01`–`D2.2.24`, `D2.3.08`–`D2.3.16`  
**Foundational Labs:** [Lab 05](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-05-Function-Calling/README.md), [Lab 06](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-06-AI-Agent/README.md), [Lab 12](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-12-Evaluation-and-Monitoring/README.md), [Lab 13](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-13-Security-and-Governance/README.md)

## 1. Architecture
```mermaid
flowchart TD
  User["User (Entra ID)"] --> Shield["Prompt Shields"]
  Shield --> Agent["Foundry Agent Service<br/>(Thread State + Long-Term Memory)"]
  Agent --> Search["Azure AI Search Tool"]
  Agent --> API["OpenAPI / Custom Function Tools"]
  API -->|High Risk| HITL["Human Approval Gate"]
  Agent --> OTel["OpenTelemetry -> App Insights"]
```

## 2. End-to-End Implementation Checklist
1. **Identity & Threading:** Bind each `thread_id` to `user_id` server-side; persist cross-session preferences in Cosmos DB.
2. **Tools:** Expose Azure AI Search (read-only) + OpenAPI/Python tools with `strict: true` schemas and server-side argument validation.
3. **Safeguards & HITL:** Enforce `max_steps`, Prompt Shields, tool allowlists, and pause for human approval on write/refund actions.
4. **Observability & Eval:** Export OpenTelemetry spans to Application Insights and run `ToolCallAccuracyEvaluator` + error analysis.
