# Final AI-103 Capstone: Production-Oriented Enterprise AI Platform

**Scope:** Integrates all **5 AI-103 Exam Domains** (`D1`–`D5`) into one cohesive, secure, observable, production-ready Azure AI architecture.

## 1. System Architecture

```mermaid
flowchart TD
  Client["Web / Voice Client"] --> APIM["Azure API Management<br/>(Rate Limit + Multi-Region Failover)"]
  APIM --> ACA["Azure Container Apps<br/>(Managed Identity + OTel Tracing)"]
  ACA --> Shield["Foundry Guardrails<br/>(Content Safety + Prompt Shields)"]
  Shield --> Router["Model Router<br/>(SLM Triage -> LLM Reasoner)"]
  Router --> Agent["Foundry Agent Service<br/>(Threads + Long-Term Memory + HITL)"]
  Agent --> Search["Azure AI Search<br/>(Hybrid + Semantic + Security Filters)"]
  Agent --> CU["Azure Content Understanding<br/>(Docs, Images, Audio, Video)"]
  Agent --> Speech["Azure AI Speech / Translator"]
  Foundry["Microsoft Foundry Resource<br/>(Private Endpoint + disableLocalAuth)"] --> Mon["Application Insights +<br/>Continuous Evals + Cost Budgets"]
```

## 2. Capstone-to-AI-103 Objective Mapping

| Component | AI-103 Domain & Objectives | Key Design Decision |
|---|---|---|
| **Service & Model Routing** | `D1.1.01`–`D1.1.14`, `D2.3.13`–`D2.3.16` | SLM for classification/routing; LLM for complex synthesis; deterministic rules engine for thresholds |
| **Infra, Deployments, & CI/CD** | `D1.2.01`–`D1.2.08` | Foundry Resource + environment Projects; PTU + Global Standard spillover; OIDC CI/CD with eval gates |
| **Security & Networking** | `D1.3.14`–`D1.3.18` | `DefaultAzureCredential` + Managed Identity + `disableLocalAuth` + Private Endpoints + Search ACLs |
| **Responsible AI & Governance** | `D1.4.01`–`D1.4.16`, `D2.2.19`–`D2.2.20`, `D3.3` | Prompt Shields, harm filters, HITL approval for write actions, provenance & trace logging |
| **RAG & Information Extraction** | `D2.1.06`–`D2.1.08`, `D5.1`–`D5.2` | Content Understanding / Doc Intelligence Markdown → Hybrid + Semantic Search |
| **Multimodal & Text/Speech** | `D3.1`–`D3.2`, `D4.1`–`D4.2` | Grounded VQA, WCAG alt-text, PII redaction, Translator, SSML/Voice agents |
| **Evaluation & Observability** | `D1.3.01`–`D1.3.13`, `D2.1.12`–`D2.1.17`, `D2.3.08`–`D2.3.12` | `azure-ai-evaluation` (Groundedness, Relevance, Tool Accuracy) + OpenTelemetry + Cost Budgets |

## 3. Cost & Production Governance Summary
- Co-locate Foundry, AI Search, and Storage in the same Azure region.
- Use `AZURE_TRACING_GEN_AI_CONTENT_RECORDING_ENABLED=false` (or PII redaction) in regulated environments.
- Set Azure Cost Management budgets (50%/80%/100% alerts) and cap agent `max_steps`.
