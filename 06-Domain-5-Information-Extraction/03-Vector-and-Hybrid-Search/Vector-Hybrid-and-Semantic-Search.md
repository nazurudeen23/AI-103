# Vector, Hybrid, & Semantic Search Grounding (Objectives D5.1.06 – D5.1.09)

**Domain:** 5 — Implement information extraction solutions (10–15%)  
**Subdomain:** 5.1 Build retrieval and grounding pipelines  
**Objectives Covered:** `D5.1.06`, `D5.1.07`, `D5.1.08`, `D5.1.09` (4 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Retrieving the right chunks is half the battle in RAG. Azure AI Search supports **Vector Search**, **Keyword (BM25) Search**, **Hybrid Search** (RRF fusion of keyword + vector), and **Semantic Ranking** (L2 deep-learning reranker + extractive captions/answers).

## 2. Learning Objectives
- Implement **semantic search**, **hybrid search**, and **vector search** (`D5.1.06`–`D5.1.08`).
- Implement **search-based grounding** (`D5.1.09`) with citations and semantic captions.

## 3. Prerequisites
- [Azure AI Search Skillsets](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/02-Azure-AI-Search/Azure-AI-Search-Skillsets.md)

## 4. Detailed Conceptual Explanation
- **Vector Search (`D5.1.08`):** Approximate Nearest Neighbor (HNSW or Exhaustive KNN) over dense embeddings. Great for synonyms and cross-lingual queries; weak on exact product codes/IDs.
- **Hybrid Search (`D5.1.07`):** Executes **both** BM25 keyword search and Vector search in parallel and fuses rankings via **Reciprocal Rank Fusion (RRF)**.
- **Semantic Search / Semantic Ranker (`D5.1.06`):** Takes the top ~50 candidates from Keyword/Hybrid search and reranks them using a cross-encoder transformer model (`query_type="semantic"`), returning `reranker_score` (0–4) + **semantic captions/answers** for grounding (`D5.1.09`).

## 5. Technical Internals
```mermaid
flowchart LR
  Q["User Query"] --> BM25["BM25 Keyword Search"]
  Q --> Vec["HNSW Vector Search"]
  BM25 --> RRF["Reciprocal Rank Fusion (Hybrid)"]
  Vec --> RRF
  RRF -->|Top 50 Candidates| Sem["Semantic Ranker (L2 Cross-Encoder)"]
  Sem -->|Top 3-5 Reranked| LLM["Foundry LLM Grounding"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Search** (`SearchClient`, HNSW vector profile, Semantic configuration)

## 8. Real-World Examples
- Legal/technical support RAG combining exact statute numbers (BM25), conceptual intent (Vector), and L2 Semantic Reranking.

## 9. Python Implementation
See [Lab 04: RAG Application](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-04-RAG-Application/README.md).

## 10. Azure Portal Implementation
In **Azure AI Search** → **Search Explorer**, test `queryType=semantic` + `semanticConfiguration` and compare `rerankerScore` against raw vector scores.

## 11. SDK/API Examples
`search_client.search(search_text=q, vector_queries=[VectorizableTextQuery(text=q, k_nearest_neighbors=50, fields="vector")], query_type="semantic", semantic_configuration_name="my-sem-cfg", top=5)`.

## 12. Security and Cost Considerations
- Semantic Ranker is billed per 1,000 semantic queries (with a free monthly tier); HNSW vector indexes consume RAM/storage—use scalar/binary quantization for massive multi-million vector indexes.

## 13. Comparison with Related Technologies
| Mode | Exact IDs? | Synonyms? | L2 Reranking? | Recommended? |
|---|---|---|---|---|
| **Keyword (BM25)** | Yes | No | No | Legacy/exact-only |
| **Vector Only** | Weak | Yes | No | Pure semantic/multimodal |
| **Hybrid (BM25+Vector)** | Yes | Yes | No | Good baseline |
| **Hybrid + Semantic Ranker** | **Yes** | **Yes** | **Yes** | **Best overall RAG quality** |

## 14. Common Mistakes
- Passing `k_nearest_neighbors=3` before Semantic Ranker (starves the reranker; use `k=50` for candidate generation, then `top=5` final results!).

## 15. Troubleshooting
- **Semantic Ranker returns error:** Ensure a `SemanticConfiguration` (specifying `title_field` and `content_fields`) is defined on the index and Semantic Ranker is enabled on the Search service.

## 16. Examination Preparation
- *"Best retrieval quality for enterprise RAG"* → **Hybrid Search + Semantic Ranker** (`k=50` candidates → `top=5`).

## 17. Practice Questions
### Beginner (5)
1. What does Hybrid Search combine? A) Keyword (BM25) + Vector search B) SQL + CSV C) TTS + STT D) OCR + Video
2. What algorithm fuses keyword and vector results in Azure AI Search? A) Reciprocal Rank Fusion (RRF) B) Backpropagation C) K-Means D) RSA
3. What does Semantic Ranker do? A) Reranks top candidates using a cross-encoder transformer for higher precision B) Generates images C) Replaces embeddings D) Deletes chunks
4. What is the most common vector index algorithm in Azure AI Search? A) HNSW B) Bubble Sort C) MD5 D) AES
5. Which `VectorQuery` class lets AI Search vectorize the query text automatically via Integrated Vectorization? A) `VectorizableTextQuery` B) `RawBytesQuery` C) `SqlQuery` D) `RegexQuery`
### Intermediate (5)
6. Why set `k_nearest_neighbors=50` when using Semantic Ranker with `top=5`? A) Gives the L2 Semantic Ranker a rich 50-candidate pool to rerank down to the best 5 B) Doubles cost C) Disables BM25 D) Forces `temperature=1`
7. When does Hybrid Search beat pure Vector Search? A) When queries mix natural language with exact codes, SKUs, acronyms, or names B) Never C) Only on images D) When index is empty
8. How can you filter out low-relevance chunks before sending them to the LLM? A) Apply a minimum `@search.reranker_score` threshold (e.g., `>= 1.5` or `2.0`) B) Set `temperature=2.0` C) Remove `top` D) Disable Semantic Ranker
9. How do you reduce RAM/storage footprint on a 10-million vector index? A) Enable vector compression (scalar or binary quantization) in the vector profile B) Delete half the docs C) Switch to BM25 only D) Increase `max_tokens`
10. What are Semantic Captions? A) Highlighted, query-relevant verbatim snippets extracted by Semantic Ranker for fast grounding/UI display B) Image alt-text C) Video subtitles D) Audio transcripts
### Advanced Scenario-Based (5)
11. Your RAG app uses `VectorizedQuery` with `k=3` and Semantic Ranker `top=3`, and still misses relevant docs that ranked #8 in BM25. Fix? A) Switch to Hybrid Search (`search_text=query` + `vector_queries`) with `k=50` candidates before Semantic Ranker `top=5` B) Lower `k` to `1` C) Remove BM25 D) Increase `temperature`
12. Users query a 5M-doc index and complain about irrelevant chunks entering the LLM prompt when no answer exists. How do you prevent this? A) Filter results by minimum `reranker_score` threshold; if 0 chunks pass, short-circuit with `"No relevant documents found"` without calling the LLM B) Send all 50 chunks to LLM C) Raise `temperature` D) Disable Semantic Ranker
13. You deploy a new index with `SemanticConfiguration` and get `SemanticQueriesNotAvailable`. Why? A) Semantic Ranker feature must be enabled at the Azure AI Search service tier (Basic/Standard+) B) `temperature=0` C) Missing Private DNS D) Wrong Python version
14. A multilingual enterprise searches English docs using Spanish queries. Which search mode bridges the language gap best? A) Vector/Hybrid search using a multilingual embedding model (e.g., `text-embedding-3-large`) + Semantic Ranker B) Keyword-only BM25 C) Regex D) Exact string match
15. How do you measure whether enabling Semantic Ranker actually improved your RAG retrieval? A) Run NDCG@5 / Recall@5 evaluation on a golden query-document relevance dataset comparing Hybrid vs. Hybrid+Semantic B) Check HTTP 200 C) Count tokens D) Guess

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Hybrid Search & Semantic Ranking — Azure AI Search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview)

## 19. Revision Summary
- **Hybrid + Semantic Ranker** (`k=50` candidates → `top=5` + `reranker_score` threshold) = gold-standard RAG retrieval.
