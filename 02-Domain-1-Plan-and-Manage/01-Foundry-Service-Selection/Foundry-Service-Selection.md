# Foundry Service & Model Selection (Objectives D1.1.01 – D1.1.14)

**Domain:** 1 — Plan and manage an Azure AI solution (25–30%)  
**Subdomain:** 1.1 Choose appropriate Foundry services for generative AI and agents  
**Objectives Covered:** `D1.1.01` – `D1.1.14` (14 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Choosing the right model, retrieval mechanism, and agent service in **Microsoft Foundry** (formerly *Azure AI Foundry*) is the highest-leverage architectural decision in any Azure AI project. Over-provisioning a frontier reasoning LLM for simple classification wastes budget and latency; under-provisioning a small model for complex multi-step tool use causes silent failures. Exam AI-103 tests your ability to map business constraints (accuracy, latency, cost, modality, freshness, memory, and tool integration) to the exact Microsoft Foundry service.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Select among **LLMs**, **SLMs**, and **multimodal models** based on task complexity, latency, and cost (`D1.1.01`–`D1.1.04`).
- Choose **Microsoft Foundry Tools** and **Foundry services** for generative tasks (`D1.1.05`, `D1.1.06`).
- Select **grounding services**, **vector search**, and **retrieval/indexing methods** (`D1.1.07`, `D1.1.08`, `D1.1.11`, `D1.1.14`).
- Select **agent workflow services**, **agent memory services**, and **agent tool integration options** (`D1.1.09`, `D1.1.12`, `D1.1.13`).
- Select **multimodal processing services** for documents, images, audio, and video (`D1.1.10`).

---

## 3. Prerequisites

- [AI & ML Fundamentals](file:///d:/research/AI-103/01-Foundations/AI-Fundamentals/AI-Fundamentals.md) (`FND.01`)
- [LLM Fundamentals](file:///d:/research/AI-103/01-Foundations/LLM-Fundamentals/LLM-Fundamentals.md) (`FND.02`)
- [Agent Engineering Fundamentals](file:///d:/research/AI-103/01-Foundations/Agent-Fundamentals/Agent-Fundamentals.md) (`FND.04`)

---

## 4. Detailed Conceptual Explanation

### Model Selection (`D1.1.01` – `D1.1.04`)
- **Large Language Models (LLMs)** (e.g., GPT-4o, GPT-4.1, reasoning o-series, Llama 3.3 70B+): Best for complex reasoning, multi-step planning, nuanced synthesis, and tool orchestration.
- **Small Language Models (SLMs)** (e.g., Phi-4, GPT-4o-mini / nano-class): 3B–14B parameters. Best for high-volume classification, routing, simple extraction, low latency, and edge/cost-sensitive workloads.
- **Multimodal Models** (e.g., GPT-4o vision/audio, Phi-4-multimodal): Accept images, audio, or text in a single unified model for VQA, chart reading, and UI inspection.

### Microsoft Foundry Tools & Generative Services (`D1.1.05`, `D1.1.06`, `D1.1.10`)
**Microsoft Foundry Tools** is the unified umbrella for Azure's specialized AI capabilities:
- **Azure Content Understanding:** Unified multimodal extraction (documents, images, audio, video) into structured JSON/Markdown using custom analyzer schemas.
- **Azure AI Search:** Enterprise retrieval, vector/hybrid/semantic search, and enrichment pipelines.
- **Azure AI Document Intelligence:** Specialized high-accuracy OCR, layout, and prebuilt document models (invoices, receipts, IDs).
- **Azure AI Speech & Translator & Language:** Specialized real-time STT/TTS, neural translation, and deterministic NLP (PII, NER, sentiment).

### Grounding, Vector Search, & Knowledge Integration (`D1.1.07`, `D1.1.08`, `D1.1.11`, `D1.1.14`)
- **Grounding:** Connecting model responses to verified external sources (Azure AI Search, Bing Grounding, SharePoint/OneLake connectors) so answers cite real data.
- **Indexing & Retrieval Selection:**
  - *Keyword (BM25):* Exact SKUs, error codes, legal citations.
  - *Vector Search:* Conceptual/semantic similarity across synonyms.
  - *Hybrid Search + Semantic Ranker:* Combines BM25 + Vector + L2 transformer reranking—the default best practice for enterprise RAG.

### Agent Workflow, Memory, & Tool Integration (`D1.1.09`, `D1.1.12`, `D1.1.13`)
- **Agent Workflow Services:** **Microsoft Foundry Agent Service** (managed runtime for threads, tool execution, and grounding) or **Microsoft Agent Framework** (code-first multi-agent orchestration).
- **Agent Memory Services:** Short-term thread state managed by Foundry Conversations/Threads; long-term memory backed by Azure AI Search, Cosmos DB, or persistent user-profile stores.
- **Agent Tool Integration:** Built-in tools (Azure AI Search, Code Interpreter, Bing Grounding), **OpenAPI** specs for REST APIs, **Model Context Protocol (MCP)** servers, **Azure Functions**, and custom Python functions.

---

## 5. Technical Internals: Model & Service Routing Decision Flow

```mermaid
flowchart TD
  Req["Incoming Workload"] --> Mod{"Input Modality?"}
  Mod -->|Unstructured Docs / Video / Audio| CU["Azure Content Understanding<br/>or Document Intelligence"]
  Mod -->|Text / Chat / Reasoning| Comp{"Task Complexity?"}
  Comp -->|Simple Routing / Classification / Low Cost| SLM["Small Language Model (SLM)<br/>e.g., Phi-4 / mini"]
  Comp -->|Complex Reasoning / Tool Calling| LLM["Large Language Model (LLM)<br/>e.g., GPT-4o / o-series"]
  Mod -->|Image VQA / Captioning| MM["Multimodal Model"]
  LLM --> Need{"Needs Private Facts<br/>or External Actions?"}
  Need -->|Private Docs| Search["Azure AI Search<br/>(Hybrid + Semantic)"]
  Need -->|Live APIs / Workflows| Agent["Foundry Agent Service<br/>(OpenAPI / MCP / Functions)"]
```

---

## 6. Architecture Diagram: Microsoft Foundry Service Ecosystem

```mermaid
flowchart LR
  App["Python App / Client"] --> Foundry["Microsoft Foundry Project<br/>(AIProjectClient)"]
  Foundry --> Models["Model Catalog<br/>(LLMs, SLMs, Multimodal, Embeddings)"]
  Foundry --> Agents["Foundry Agent Service<br/>(Memory + Tool Execution)"]
  Agents --> Knowledge["Knowledge & Grounding<br/>(Azure AI Search, Bing, SharePoint)"]
  Agents --> Tools["Action Tools<br/>(OpenAPI, MCP, Azure Functions)"]
  Foundry --> FTools["Foundry Tools<br/>(Content Understanding, Speech, Translator)"]
```

---

## 7. Azure Services Involved

- **Microsoft Foundry** (Model Catalog, Project, Agent Service)
- **Azure AI Search** (Vector, Hybrid, Semantic retrieval)
- **Azure Content Understanding** (Multimodal schema-driven extraction)
- **Azure AI Document Intelligence / Speech / Translator / Language**
- **Azure Cosmos DB / Azure SQL** (Long-term agent memory & transactional state)

---

## 8. Real-World Examples

1. **Cost-Optimized Support Triage:** An SLM classifies 100k tickets/day (`D1.1.03`), while only complex escalations route to a frontier LLM (`D1.1.02`) backed by Azure AI Search (`D1.1.07`) and an Order API OpenAPI tool (`D1.1.13`).
2. **Multimodal Claims Processing:** Damaged car photos + PDF police reports + recorded adjuster audio are processed by **Azure Content Understanding** (`D1.1.10`) into structured JSON, then indexed in **Azure AI Search** (`D1.1.11`) for an adjuster agent (`D1.1.09`).

---

## 9. Python Implementation

Local-only **Foundry Service & Model Selector** helper (zero Azure cost) encoding exam decision rules:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class WorkloadSpec:
    modality: str          # "text", "multimodal", "document_batch"
    complexity: str        # "low", "high"
    needs_live_actions: bool
    needs_private_facts: bool
    strict_low_cost: bool

def recommend_foundry_stack(spec: WorkloadSpec) -> dict[str, str]:
    if spec.modality == "document_batch":
        model = "Azure Content Understanding / Document Intelligence"
    elif spec.modality == "multimodal":
        model = "Multimodal LLM (e.g., GPT-4o)"
    elif spec.complexity == "low" and spec.strict_low_cost:
        model = "Small Language Model (SLM, e.g., Phi-4 / mini)"
    else:
        model = "Large Language Model (LLM, e.g., GPT-4o / reasoning)"

    retrieval = "Azure AI Search (Hybrid + Semantic)" if spec.needs_private_facts else "None"
    orchestration = "Foundry Agent Service (Tools + Memory)" if spec.needs_live_actions else "Direct Model / RAG"
    return {"model_or_tool": model, "retrieval": retrieval, "orchestration": orchestration}

if __name__ == "__main__":
    print(recommend_foundry_stack(WorkloadSpec("text", "low", False, False, True)))
    print(recommend_foundry_stack(WorkloadSpec("text", "high", True, True, False)))
```

---

## 10. Azure Portal Implementation

In **Microsoft Foundry** (`ai.azure.com`):
1. Open **Model catalog** → Compare benchmarks (quality, latency, cost, context window) across LLMs, SLMs, and multimodal models.
2. Open **Connected resources / Connections** → Link Azure AI Search, Blob Storage, or Bing Grounding to your Foundry project.

---

## 11. SDK/API Examples

With `azure-ai-projects`, you enumerate available deployments and connections on your project via `project_client.deployments.list()` and `project_client.connections.list()`.

---

## 12. Security and Cost Considerations

- **Tiered Routing:** Routing simple tasks to SLMs and complex tasks to LLMs can cut inference spend by 60–80%.
- **Prebuilt vs. Generative:** Use prebuilt Foundry Tools (e.g., Azure AI Language PII detection, Translator) when deterministic speed and lower per-unit cost beat prompting an LLM.

---

## 13. Comparison with Related Technologies

| Need | Best Choice | Why Not the Alternative? |
|---|---|---|
| **Simple classification, low cost** | SLM (Phi-4 / mini) | Frontier LLM is 10–30× more expensive and slower |
| **Multimodal docs + audio + video → JSON** | Azure Content Understanding | Writing custom OCR + ASR + LLM glue code is brittle |
| **Exact SKU + synonym search** | Azure AI Search (Hybrid + Semantic) | Pure vector search misses exact SKU/code matches |
| **Managed agent threads + tools** | Foundry Agent Service | Raw `chat.completions` requires manual state & tool loops |

---

## 14. Common Mistakes

- Using pure vector search when users search by exact part numbers or error codes (use **Hybrid Search**).
- Choosing an LLM for every task instead of evaluating SLMs or specialized Foundry Tools.
- Forgetting long-term memory requirements when users expect agents to recall preferences across sessions.

---

## 15. Troubleshooting

- **Poor retrieval on technical IDs:** Switch from pure vector search to **Hybrid Search** (BM25 + vector) with Semantic Ranking.
- **High cost on simple extraction:** Benchmark an SLM or Azure Content Understanding instead of a frontier reasoning model.

---

## 16. Examination Preparation

- Look for **"lowest cost / edge / simple classification"** → **SLM**.
- Look for **"exact codes AND conceptual meaning"** → **Hybrid Search**.
- Look for **"extract structured fields from mixed PDFs, images, audio, video"** → **Azure Content Understanding**.
- Look for **"connect agent to external REST APIs"** → **OpenAPI tool / MCP / Azure Functions**.

---

## 17. Practice Questions

### Beginner (5)
1. **Which model type is optimized for low latency and low cost on simple classification tasks?**
   - A) Small Language Model (SLM)
   - B) Video generation model
   - C) Frontier reasoning LLM
   - D) Speech synthesis model
2. **Which Azure service is the primary enterprise retrieval and vector/hybrid search engine for RAG?**
   - A) Azure Key Vault
   - B) Azure AI Search
   - C) Azure Monitor
   - D) Azure Translator
3. **Which Foundry Tool unifies extracting structured JSON from documents, images, audio, and video?**
   - A) Azure Content Understanding
   - B) Azure DNS
   - C) Azure Bastion
   - D) Azure Batch
4. **What does grounding an LLM do?**
   - A) Anchors responses in retrieved external data to reduce hallucinations
   - B) Increases temperature
   - C) Deletes conversation history
   - D) Disables RBAC
5. **Which protocol/spec lets an agent call external REST APIs without writing custom HTTP client boilerplate?**
   - A) OpenAPI tool specification (or MCP)
   - B) SMTP
   - C) FTP
   - D) ICMP

### Intermediate (5)
6. **Users search your knowledge base using both natural-language questions and exact error codes like `ERR-4092`. Which retrieval method should you select?**
   - A) Pure keyword search only
   - B) Hybrid search (BM25 keyword + vector) with semantic ranking
   - C) Pure vector search only
   - D) Fine-tuning
7. **You need an agent to remember a user's workspace preferences across separate conversations months apart. What should you select?**
   - A) Long-term persistent memory store (e.g., Cosmos DB / Azure AI Search) alongside thread state
   - B) Increase `max_tokens`
   - C) Set `temperature=0`
   - D) Stateless completions only
8. **When should you select a multimodal model (e.g., GPT-4o) over a text-only LLM?**
   - A) When the input includes images, charts, or UI screenshots that must be reasoned over directly
   - B) When processing only CSV numbers
   - C) When you want to disable vision
   - D) When running SQL joins
9. **Which Foundry capability manages conversation threads, tool-calling loops, and knowledge connections out of the box?**
   - A) Microsoft Foundry Agent Service
   - B) Azure Storage Explorer
   - C) Azure Policy
   - D) Network Watcher
10. **You need to translate 50 million words of product catalog text into 20 languages with custom glossary terms at minimal cost. Which service fits best?**
    - A) Azure Translator (with Custom Translator)
    - B) Frontier reasoning LLM
    - C) Image generation model
    - D) Speech-to-Text

### Advanced Scenario-Based (5)
11. **An insurance firm processes claims containing scanned PDFs, damage photos, and recorded phone interviews, and needs structured JSON output to feed an adjuster agent. What should you recommend?**
    - A) Azure Content Understanding for multimodal extraction → index into Azure AI Search → Foundry Agent Service for adjuster Q&A
    - B) Fine-tune a text-only SLM on raw MP3 bytes
    - C) Use Bing Grounding for private claim photos
    - D) Store everything in Key Vault
12. **A global e-commerce app handles 200,000 daily queries: 80% are simple order-status lookups, and 20% are complex multi-policy dispute resolutions. How do you optimize cost and quality?**
    - A) Route simple lookups to an SLM + tool call, and escalate complex disputes to a frontier LLM
    - B) Run all 200,000 queries on the largest reasoning model
    - C) Disable tools for all queries
    - D) Use pure keyword search for disputes
13. **An agent needs to query both internal SharePoint policies and live inventory in a private SAP REST API. Which tool/knowledge combination should you select?**
    - A) Knowledge integration (Azure AI Search / SharePoint connector) + OpenAPI/MCP or Azure Function tool for the SAP API
    - B) Fine-tuning on SAP inventory nightly
    - C) Code Interpreter only
    - D) Image inpainting
14. **Your RAG system uses pure vector search, and users complain that searching for exact product SKU `AX-900-B` returns unrelated products. Why, and what is the fix?**
    - A) Dense embeddings smooth over exact alphanumeric tokens; switch to **Hybrid Search** (BM25 + vector)
    - B) Increase `temperature` to 1.5
    - C) Remove chunking
    - D) Use a larger `max_tokens`
15. **You are designing a multi-agent workflow where a Researcher agent gathers facts, a Writer agent drafts reports, and a Compliance agent checks policy. Which service/framework is appropriate?**
    - A) Microsoft Foundry Agent Service / Microsoft Agent Framework for multi-agent orchestration
    - B) Azure Translator
    - C) Azure AI Vision OCR only
    - D) Static HTML pages

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **A** — SLMs optimize cost and latency for simple tasks.
2. **B** — Azure AI Search is the core RAG retrieval engine.
3. **A** — Azure Content Understanding handles multimodal extraction into structured schemas.
4. **A** — Grounding anchors answers in retrieved facts.
5. **A** — OpenAPI specs (and MCP) integrate REST APIs/tools declaratively.
6. **B** — Hybrid search combines exact keyword matching (error codes) with semantic vector search.
7. **A** — Cross-session memory requires persistent storage beyond a single thread.
8. **A** — Multimodal models reason directly over visual + text inputs.
9. **A** — Foundry Agent Service manages threads, tools, and knowledge.
10. **A** — Azure Translator is purpose-built and cost-effective for high-volume translation with glossaries.
11. **A** — Content Understanding + AI Search + Foundry Agent Service handles all modalities end-to-end.
12. **A** — Model routing (SLM for simple, LLM for complex) maximizes ROI.
13. **A** — Search/SharePoint for unstructured knowledge + OpenAPI/Functions for live APIs.
14. **A** — Hybrid search preserves exact keyword/SKU matching alongside semantic similarity.
15. **A** — Foundry Agent Service / Agent Framework supports multi-agent orchestration.

</details>

---

## 18. Official Microsoft References

- [Microsoft Foundry Models Overview](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/models)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview)
- [Azure Content Understanding Overview](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)

---

## 19. Revision Summary

- **LLMs** = complex reasoning; **SLMs** = low cost/latency; **Multimodal** = vision/audio + text.
- **Hybrid Search + Semantic Ranker** = default best practice for enterprise RAG.
- **Foundry Agent Service** = managed threads, memory, and tools (Search, OpenAPI, MCP, Functions).
