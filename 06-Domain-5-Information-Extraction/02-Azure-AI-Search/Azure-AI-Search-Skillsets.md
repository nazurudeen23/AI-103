# Azure AI Search: Indexing & Enrichment Skillsets (Objectives D5.1.05, D5.1.10 – D5.1.14, D5.1.16, D5.1.17)

**Domain:** 5 — Implement information extraction solutions (10–15%)  
**Subdomain:** 5.1 Build retrieval and grounding pipelines  
**Objectives Covered:** `D5.1.05`, `D5.1.10`–`D5.1.14`, `D5.1.16`, `D5.1.17` (8 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
**Azure AI Search** is not just a database—its **Indexers and Skillsets** provide a managed AI enrichment pipeline that cracks documents, runs **built-in** and **custom enrichment skills** (OCR, text, image, layout, chunking, embeddings), and projects clean searchable fields into your index.

## 2. Learning Objectives
- Configure **content indexing** (`D5.1.05`) and **document processing pipelines** (`D5.1.17`).
- Configure **built-in enrichment skills** (`D5.1.10`) and **custom enrichment skills** (`D5.1.11`).
- Implement **text**, **image**, **layout**, and **OCR** enrichment (`D5.1.12`–`D5.1.14`, `D5.1.16`).

## 3. Prerequisites
- [Multimodal Data Ingestion](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/01-Data-Ingestion/Multimodal-Data-Ingestion.md)

## 4. Detailed Conceptual Explanation
- **Index Components:** `SearchIndex` (fields with `searchable`, `filterable`, `facetable`, `sortable`, `vector_search`), `DataSource`, `Skillset`, `Indexer`.
- **Built-In Enrichment Skills (`D5.1.10`, `D5.1.12`–`D5.1.14`, `D5.1.16`):**
  - *OCR Skill / Document Layout Skill:* Extracts text and Markdown/layout structure from scanned PDFs and images (`normalized_images`).
  - *Text Split Skill:* Chunks text into overlapping passages.
  - *Azure OpenAI Embedding Skill:* Generates vectors during indexing (**Integrated Vectorization**).
  - *Image Analysis Skill / Entity / PII / Key Phrase Skills:* Enriches images and text.
- **Custom Enrichment Skills (`D5.1.11`):** `WebApiSkill` calling an Azure Function / Container App (e.g., for proprietary taxonomy tagging or custom Content Understanding logic).
- **Index Projections:** Map 1 parent PDF → $N$ child chunk documents in the index (1:N relationship) so each chunk has its own vector!

## 5. Technical Internals
```mermaid
flowchart LR
  DS["Data Source (Blob)"] --> Crack["Document Cracking"]
  Crack --> Sk["Skillset:<br/>OCR / Layout / Split /<br/>Embedding / Custom WebApiSkill"]
  Sk --> Proj["Index Projections<br/>(1 Doc -> N Chunk Records)"]
  Proj --> Idx["Azure AI Search Index"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Search** (Indexers, Skillsets, Index Projections)
- **Azure Functions** (Custom `WebApiSkill`)
- **Microsoft Foundry** (Integrated Embedding & AI Services attachment)

## 8. Real-World Examples
- Indexing 20,000 scanned engineering PDFs using **OCR Skill + Text Split Skill + Azure OpenAI Embedding Skill + Index Projections** with zero external orchestration code.

## 9. Python Implementation
See [Lab 04](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-04-RAG-Application/README.md) and [Lab 10](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-10-Document-Intelligence/README.md).

## 10. Azure Portal Implementation
In **Azure AI Search** → **Skillsets** / **Indexers**, inspect the enrichment tree, debug errors with **Debug Sessions**, and monitor **Execution History**.

## 11. SDK/API Examples
`SearchIndexerClient.create_or_update_skillset(...)` (`azure.search.documents.indexes`).

## 12. Security and Cost Considerations
- Attach a **Microsoft Foundry / Azure AI Services** resource to the skillset (free tier only allows 20 docs/indexer!).
- Use **Incremental Enrichment Caching** (`cache` storage) so unchanged skills aren't re-run when only 1 skill changes.

## 13. Comparison with Related Technologies
| Skill Type | Use Case |
|---|---|
| **Built-In Skill** | OCR, Layout, Text Split, Embeddings, PII, Key Phrases |
| **Custom `WebApiSkill`** | Proprietary business logic, custom ML, bespoke chunking via Azure Function |

## 14. Common Mistakes
- Forgetting **Index Projections** when chunking, resulting in an array of chunks in 1 document instead of 1 searchable vector record per chunk!
- Leaving the free 20-document cognitive services limit in place for production indexers.

## 15. Troubleshooting
- **OCR skipped on PDFs:** Set `data_to_extract="contentAndMetadata"` and `image_action="generateNormalizedImages"` on the Indexer configuration.

## 16. Examination Preparation
- *"1 PDF produces N independent vector-searchable chunks in an Indexer"* → **Index Projections** + **Text Split Skill** + **Embedding Skill**.
- *"Run custom Python logic inside an AI Search Indexer"* → **Custom `WebApiSkill`** (Azure Function).

## 17. Practice Questions
### Beginner (5)
1. What does a Skillset in Azure AI Search do? A) Chains AI enrichment steps (OCR, chunking, embeddings, custom skills) during indexing B) Hosts web UIs C) Manages VNet DNS D) Replaces Entra ID
2. How do you run custom Python code inside an AI Search Indexer? A) Custom `WebApiSkill` (e.g., Azure Function) B) `temperature=0` C) Key Vault D) Speech SDK
3. What do Index Projections solve? A) Mapping 1 parent document into N separate chunk records in the index B) Increasing `max_tokens` C) Disabling OCR D) Compressing MP4s
4. Which indexer setting is required so the OCR skill receives pages from scanned PDFs? A) `image_action="generateNormalizedImages"` B) `temperature=0` C) `top_p=1` D) `stream=True`
5. Which built-in skill generates vectors during indexing? A) Azure OpenAI Embedding Skill B) Translator Skill C) DNS Skill D) Bastion Skill
### Intermediate (5)
6. Your indexer stops enriching after 20 documents with a quota/billing error. Why? A) It is using the default free AI Services attachment instead of a paid Foundry/AI Services resource B) Index is full at 20 docs C) Python 3.14 error D) `max_tokens` too low
7. How do you avoid re-running expensive OCR on 10,000 PDFs when you only tweak your downstream custom skill? A) Enable **Incremental Enrichment Caching** on the skillset B) Delete the index C) Disable OCR D) Use `temperature=0`
8. Which field attributes must be set on a `SearchField` to support `group_ids` OData filtering? A) `filterable=True` B) `searchable=True` only C) `sortable=False` D) `hidden=True`
9. What is **Integrated Vectorization**? A) Embedding documents at index time *and* embedding user queries at search time inside Azure AI Search using a linked embedding skill/vectorizer B) Manual CSV export C) Fine-tuning LLMs D) Image inpainting
10. Which built-in skill preserves Markdown headings and tables during indexer document cracking? A) Document Layout Skill B) Sentiment Skill C) Speech Skill D) Key Vault
### Advanced Scenario-Based (5)
11. An AI Search Indexer cracks 1,000 scanned PDFs, splits them into 20 chunks each, and embeds them, but vector search returns the whole 50-page PDF instead of individual chunks. What is misconfigured? A) Missing **Index Projections** (`indexProjections`) to project each chunk as its own child index document B) `temperature` is too high C) Missing TTS D) Wrong `top_p`
12. You must tag indexed contracts with an internal proprietary risk score computed by an existing Python microservice during indexing. Best integration? A) Add a Custom `WebApiSkill` pointing to the microservice (via Azure Function/ACA with Entra/Private Link) in the skillset B) Run manual scripts monthly C) Paste risk scores in system prompt D) Disable indexing
13. Your indexer processes both digital-native PDFs and scanned-image PDFs. OCR fails on pages with embedded images inside PDFs. Fix? A) Enable `generateNormalizedImages` + OCR/Document Layout Skill in the skillset B) Set `data_to_extract="storageMetadata"` C) Disable vector search D) Use Speech SDK
14. A custom `WebApiSkill` times out under heavy indexer concurrency. How do you stabilize it? A) Configure `batchSize`, `degreeOfParallelism`, and timeout on the `WebApiSkill` and scale the Azure Function plan B) Remove the skillset C) Set `temperature=0` D) Disable logging
15. How do you ensure query-time vectorization always matches index-time vectorization? A) Configure **Integrated Vectorization** (`VectorSearch` vectorizer pointing to the exact same Foundry embedding deployment used in the Embedding Skill) B) Use two different embedding models C) Skip embeddings at query time D) Use regex

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Skillsets & Index Projections in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/cognitive-search-working-with-skillsets)

## 19. Revision Summary
- **Skillset:** `generateNormalizedImages` → OCR/Layout → Text Split → Embedding Skill → **Index Projections** (1→N chunks).
- **Integrated Vectorization:** Same embedding deployment for both indexing and query-time vectorization.
