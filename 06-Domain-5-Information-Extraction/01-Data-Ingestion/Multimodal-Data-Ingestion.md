# Multimodal Data Ingestion & RAG Pipelines (Objectives D5.1.01 – D5.1.04, D5.1.15, D5.1.18, D5.1.19)

**Domain:** 5 — Implement information extraction solutions (10–15%)  
**Subdomain:** 5.1 Build retrieval and grounding pipelines  
**Objectives Covered:** `D5.1.01`–`D5.1.04`, `D5.1.15`, `D5.1.18`, `D5.1.19` (7 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Enterprise knowledge lives across **PDFs/Word docs**, **images/diagrams**, **recorded audio**, and **videos**. Domain 5 tests how you design **multimodal ingestion pipelines**, index them into **Azure AI Search**, and wire retrieval into **workflows** and **agent tools**.

## 2. Learning Objectives
- Implement **document**, **image**, **audio**, and **video ingestion** (`D5.1.01`–`D5.1.04`).
- Design **RAG ingestion architecture** (`D5.1.15`).
- Integrate retrieval with **workflows** (`D5.1.18`) and **agent tools** (`D5.1.19`).

## 3. Prerequisites
- [RAG Architecture & Implementation](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/03-RAG/RAG-Architecture-and-Implementation.md)

## 4. Detailed Conceptual Explanation
- **Multimodal Ingestion (`D5.1.01`–`D5.1.04`):**
  - *Documents:* Document Intelligence / Content Understanding → Markdown + tables → chunking.
  - *Images:* Multimodal captioning / OCR / Content Understanding → text description + vector embedding.
  - *Audio:* Azure AI Speech / Content Understanding → timestamped transcript → chunking.
  - *Video:* Content Understanding video analyzer → segment transcripts + visual descriptions + `start/end` timestamps.
- **Push vs. Pull Ingestion (`D5.1.15`):**
  - *Pull (Azure AI Search Indexers):* Scheduled or change-tracking ingestion directly from Azure Blob Storage / OneLake / Cosmos DB with built-in Skillsets.
  - *Push (SearchClient SDK):* Custom Python pipeline processes complex files (Content Understanding, custom chunking, ACLs) and calls `upload_documents` / `merge_or_upload_documents`.

## 5. Technical Internals
```mermaid
flowchart LR
  Blob["Blob Storage<br/>(PDF, PNG, MP3, MP4)"] --> Prep["Multimodal Extraction<br/>(Content Understanding / Doc Intel / Speech)"]
  Prep --> Chunk["Chunking + Metadata + ACLs"]
  Chunk --> Emb["Embedding Model"]
  Emb --> Search["Azure AI Search Index"]
  Search --> WF["RAG Workflow / Agent Tool"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure Blob Storage / OneLake**
- **Azure AI Search** (Indexers, Skillsets, Push API)
- **Azure Content Understanding / Document Intelligence / Speech**

## 8. Real-World Examples
- Indexing engineering PDFs, architecture PNGs, and town-hall MP4s into a single unified Azure AI Search index queried by an Employee Assistant agent.

## 9. Python Implementation
See [Lab 04](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-04-RAG-Application/README.md) and [Lab 11](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-11-Content-Understanding/README.md).

## 10. Azure Portal Implementation
In **Azure AI Search** → **Import and vectorize data**, configure Blob Storage data source, integrated vectorization, and incremental indexing schedule.

## 11. SDK/API Examples
`SearchClient.merge_or_upload_documents(documents=[...])` for push ingestion; `SearchIndexerClient` for pull indexers.

## 12. Security and Cost Considerations
- Use **incremental indexing** (change detection / ETag / high-watermark) so unchanged blobs aren't re-OCR'd or re-embedded daily!

## 13. Comparison with Related Technologies
| Ingestion Mode | Best For |
|---|---|
| **Pull (AI Search Indexer)** | Turnkey Blob/SQL/Cosmos sync with built-in/integrated vectorization |
| **Push (Python SDK)** | Custom Content Understanding pipelines, complex ACLs, bespoke chunking |

## 14. Common Mistakes
- Re-indexing all 100,000 blobs from scratch every night instead of using incremental change tracking.

## 15. Troubleshooting
- **Deleted blobs still appear in RAG:** Enable **soft-delete tracking** or a deletion-detection policy on the AI Search data source.

## 16. Examination Preparation
- *"Automatically detect new/modified blobs and vectorize without custom worker code"* → **Azure AI Search Indexer + Integrated Vectorization**.
- *"Custom multimodal pre-processing + bespoke ACLs"* → **Push API (`merge_or_upload_documents`)**.

## 17. Practice Questions
### Beginner (5)
1. What are the two ways to populate an Azure AI Search index? A) Pull (Indexers) and Push (`SearchClient` SDK) B) FTP and SMTP C) DNS and DHCP D) SSH and RDP
2. How do you ingest audio files into a text/vector RAG index? A) Transcribe with Speech/Content Understanding, chunk with timestamps, and embed B) Embed raw MP3 bytes directly as text C) Run OCR D) Use `images.edit`
3. Why use incremental indexing? A) Avoid re-processing and re-billing embeddings for unchanged documents B) Delete old indexes C) Increase `temperature` D) Disable RBAC
4. What happens if a blob is deleted in Storage without a deletion-detection policy? A) Stale chunks remain in the Search index B) Storage deletes the index C) RBAC resets D) `429` error
5. How do you wire retrieval into a Foundry Agent? A) Attach Azure AI Search as an agent tool (`AzureAISearchTool` / custom search function) B) Paste the entire index into system prompt C) Use `images.generate` D) Disable threads
### Intermediate (5)
6. When is **Push ingestion** preferred over an Azure AI Search **Pull Indexer**? A) When you need custom Python pre-processing (e.g., Content Understanding Pro-mode, custom Markdown table chunking) B) When you want zero code C) Never D) Only for SQL
7. How do you make an image-heavy architecture diagram searchable in a text+vector RAG index? A) Generate a detailed visual description + OCR via Content Understanding/Multimodal LLM and index that text + embedding B) Store only filename `fig1.png` C) Use Speech-to-Text D) Skip images
8. What metadata fields should every multimodal chunk carry in the index? A) `source_uri`, `modality`, `page_or_timestamp`, and `allowed_groups` (ACLs) B) Only `text` C) `temperature` D) API keys
9. How do you avoid chunking delays when a 500-page PDF is uploaded? A) Process asynchronously via Event Grid / Storage Queue → worker → Push API (or scheduled Indexer) B) Process synchronously in the browser HTTP request C) Truncate after page 5 D) Increase `max_tokens`
10. Which Search operation updates existing documents or inserts new ones idempotently? A) `merge_or_upload_documents` B) `delete_documents` C) `create_index` D) `get_statistics`
### Advanced Scenario-Based (5)
11. A company stores PDFs, PNG flowcharts, and MP4 training videos in Blob Storage. Users want one chatbot that answers across all three with page/timestamp citations. Design the ingestion pipeline. A) Event-driven worker routes by MIME type → Content Understanding extracts Markdown/captions/timestamped segments → Semantic chunker adds `source_uri`, `location` (page/timestamp), and `allowed_groups` → Embed + Push to unified Azure AI Search index B) Put all files in GPT-4o chat C) Run Document Intelligence on MP4s D) Run Speech SDK on PNGs
12. After deleting confidential HR docs from Blob Storage, employees can still retrieve them in RAG. Why? A) No soft-delete / blob deletion-detection policy configured on the Indexer (or Push pipeline didn't call `delete_documents`) B) `temperature` is too high C) Vector search ignores deletions D) Private Endpoint cached them
13. Your ingestion pipeline re-embeds 50,000 unchanged PDFs every night, costing $400/day. Fix? A) Track document content hash / ETag high-watermark and only re-extract/re-embed modified or new files B) Switch to `temperature=0` C) Delete the index D) Use smaller `max_tokens`
14. An agent needs to query two separate indexes: `policies-idx` and `incidents-idx`. How do you expose this cleanly? A) Expose two distinct, well-described search tools (`search_policies`, `search_incidents`) or a parameterized search tool so the agent routes queries accurately B) Merge unrelated schemas blindly C) Paste both indexes into system prompt D) Disable tools
15. How do you verify ingestion quality automatically after each batch run? A) Check Indexer execution history/warnings + assert non-empty extracted text, valid embedding dimensions, and chunk counts per source doc B) Check HTTP 200 on blob upload only C) Tune `top_p` D) Check `pip list`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Azure AI Search Indexers & Data Ingestion](https://learn.microsoft.com/en-us/azure/search/search-indexer-overview)

## 19. Revision Summary
- **Pull (Indexers)** = turnkey sync; **Push (SDK)** = custom Content Understanding / bespoke chunking.
- Always track **incremental changes** and **deletions**; store `source_uri`, `page/timestamp`, and `ACLs` on every chunk.
