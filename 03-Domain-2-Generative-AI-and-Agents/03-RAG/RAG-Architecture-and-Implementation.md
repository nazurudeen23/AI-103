# RAG Architecture & Implementation (Objectives D2.1.06 – D2.1.08)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomain:** 2.1 Build generative applications using Foundry  
**Objectives Covered:** `D2.1.06`, `D2.1.07`, `D2.1.08` (3 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
**Retrieval-Augmented Generation (RAG)** is the standard enterprise pattern for grounding LLMs on private, up-to-date data with verifiable citations—without retraining model weights.

## 2. Learning Objectives
- Explain RAG principles and when to use RAG vs. fine-tuning (`D2.1.06`).
- Design an end-to-end **RAG architecture** (ingestion, chunking, indexing, hybrid retrieval, reranking, grounded generation) (`D2.1.07`).
- Implement a **RAG application** in Python with citations (`D2.1.08`).

## 3. Prerequisites
- [Generative AI Engineering](file:///d:/research/AI-103/01-Foundations/Generative-AI/Generative-AI-Engineering.md)
- [Foundry Service Selection](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/01-Foundry-Service-Selection/Foundry-Service-Selection.md)

## 4. Detailed Conceptual Explanation
1. **Indexing Pipeline (Offline/Async):** Extract text/layout → Chunk (e.g., 512–1,024 tokens with 10–15% overlap, respecting headings/tables) → Generate embeddings → Store text + vector + metadata/ACLs in **Azure AI Search**.
2. **Query Pipeline (Online):** Embed user query → Run **Hybrid Search** (BM25 + Vector) + **Semantic Ranker** (L2 reranking) → Select top-$k$ chunks (3–5) → Construct grounded prompt with chunk IDs → Generate answer with inline citations `[doc_id]`.

## 5. Technical Internals
```mermaid
flowchart LR
  subgraph Ingest["Ingestion & Indexing"]
    Docs["PDFs / Docs"] --> Extract["Content Understanding /<br/>Doc Intelligence"]
    Extract --> Chunk["Semantic Chunking<br/>(512-1024 tok + overlap)"]
    Chunk --> Emb["Embedding Model"]
    Emb --> Idx["Azure AI Search Index"]
  end
  subgraph Query["Online RAG Query"]
    Q["User Query"] --> Ret["Hybrid Search +<br/>Semantic Ranker"]
    Idx --> Ret
    Ret --> TopK["Top-K Grounded Chunks"]
    TopK --> LLM["Foundry LLM<br/>(temperature=0.0)"]
    LLM --> Ans["Grounded Answer + Citations"]
  end
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Search** (Vector, Hybrid, Semantic Ranker, Security Filters)
- **Microsoft Foundry** (Embedding & Chat/Reasoning models)
- **Azure Content Understanding / Document Intelligence** (Complex PDF extraction)

## 8. Real-World Examples
- Enterprise HR/IT policy assistant citing exact policy section numbers and refusing out-of-scope questions.

## 9. Python Implementation
See [Lab 04: RAG Application](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-04-RAG-Application/README.md) for the complete executable RAG pipeline with chunking, hybrid scoring, grounded prompt construction, and citation verification.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Playgrounds → Chat → Add your data** → Connect an **Azure AI Search** index and enable **Strictness** and **Retrieved documents** count.

## 11. SDK/API Examples
Use `azure-search-documents` (`SearchClient.search(..., vector_queries=[VectorizedQuery(...)], query_type="semantic")`) + `AIProjectClient.get_openai_client()`.

## 12. Security and Cost Considerations
- **Security Trimming:** Filter Azure AI Search queries by Entra user/group IDs before passing chunks to the LLM.
- **Cost:** Retrieve top 3–5 reranked chunks rather than top 20 to minimize input tokens.

## 13. Comparison with Related Technologies
| Pattern | Freshness | Citations | Cost |
|---|---|---|---|
| **RAG** | Real-time / near-real-time | Yes (chunk/doc IDs) | Per-query search + tokens |
| **Long-Context Stuffing** | Manual | Hard to pinpoint | Very high input token cost |
| **Fine-Tuning** | Static at training time | No | Training + hosting |

## 14. Common Mistakes
- Fixed-character chunking that splits tables or sentences mid-thought.
- Using different embedding models for indexing vs. querying.
- Omitting overlap between chunks, losing boundary context.

## 15. Troubleshooting
- **Missing relevant chunk:** Enable **Hybrid Search + Semantic Ranker**; inspect chunk size and overlap.
- **Hallucinated citations:** Enforce `temperature=0.0` and verify returned `[id]`s exist in the retrieved set.

## 16. Examination Preparation
- *"Private data + citations + frequent updates"* → **RAG with Azure AI Search**.
- *"Exact part numbers + conceptual meaning"* → **Hybrid Search + Semantic Ranker**.

## 17. Practice Questions
### Beginner (5)
1. What are the two main phases of RAG? A) Indexing (ingest) and Query (retrieve + generate) B) Training and Backprop C) DNS and DHCP D) Compilation and Linking
2. Why include chunk overlap (e.g., 10–15%)? A) Preserve context across chunk boundaries B) Double storage cost C) Disable vector search D) Increase temperature
3. Which Azure service is purpose-built for RAG retrieval? A) Azure AI Search B) Azure Bastion C) Azure DNS D) Key Vault
4. Why set `temperature=0.0` in RAG generation? A) Stick faithfully to retrieved facts B) Be more creative C) Skip citations D) Increase latency
5. What enables verifiable citations in RAG? A) Including source doc/chunk IDs in retrieved context and prompting the model to cite them B) Fine-tuning C) Increasing `top_p` D) Removing chunking
### Intermediate (5)
6. What does Semantic Ranker do in Azure AI Search? A) Uses transformer reranking on top candidates from hybrid search to boost relevance B) Generates images C) Replaces embeddings D) Deletes chunks
7. Why is Layout/Markdown-aware chunking better than naive character splitting? A) Preserves headings and table integrity B) Uses zero tokens C) Disables OCR D) Skips indexing
8. What happens if you index with `text-embedding-3-large` and query with `text-embedding-3-small`? A) Vector spaces/dimensions mismatch, breaking retrieval B) Works better C) Auto-converts D) Free queries
9. How do you enforce document-level permissions in a shared RAG index? A) OData security filter on Entra group/user metadata in AI Search B) System prompt rule C) `max_tokens=50` D) Higher temperature
10. When is long-context stuffing worse than RAG? A) When corpus exceeds context window, or per-query token cost/latency must stay low B) Always better C) Never D) When using Python
### Advanced Scenario-Based (5)
11. Users ask about "PTO carryover" and get 0 results because the PDF says "Annual Leave Rollover". Your index uses keyword-only BM25. What fixes this? A) Add vector embeddings (Hybrid Search) + Semantic Ranker B) Increase `max_tokens` C) Set `temperature=1.0` D) Disable chunking
12. A RAG app retrieves the right chunk, yet the LLM still answers from outdated pretraining knowledge. What two fixes apply? A) Strengthen system grounding instruction ("Answer ONLY from context") + set `temperature=0.0` + run groundedness evals B) Increase `top_p` C) Remove AI Search D) Fine-tune on old data
13. Complex financial tables in PDFs lose column alignment when extracted as plain text, causing wrong RAG answers. What should you change? A) Use Document Intelligence / Content Understanding Markdown layout extraction + table-aware chunking B) Shrink chunk size to 50 chars C) Disable embeddings D) Increase `temperature`
14. Your RAG index has 5M chunks and P95 retrieval latency must stay under 100ms. What Azure AI Search feature helps? A) HNSW vector indexing + appropriate Search replicas/partitions + `top_k` tuning B) Fine-tuning LLM C) Storing vectors in CSV D) Disabling indexes
15. How do you detect if a RAG deployment's retrieval step (not the LLM) is failing? A) Evaluate retrieval metrics (Recall@k, MRR, NDCG) separately from generation metrics (Groundedness, Coherence) B) Check HTTP 200 only C) Increase `max_tokens` D) Tune `frequency_penalty`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [RAG in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)

## 19. Revision Summary
- **Ingest:** Layout-aware Markdown → Chunk + Overlap → Same Embedding Model → Azure AI Search.
- **Query:** Hybrid + Semantic Ranker → Top-K → Grounded Prompt (`temperature=0.0`) + Citations.
