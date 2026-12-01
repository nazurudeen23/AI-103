# Project 01: Enterprise RAG Knowledge Assistant

**Objectives Integrated:** `D1.1.07`–`D1.1.08`, `D1.3.11`–`D1.3.18`, `D2.1.06`–`D2.1.08`, `D2.1.14`–`D2.1.17`, `D5.1.01`, `D5.1.05`–`D5.1.10`, `D5.2.02`–`D5.2.03`, `D5.2.10`  
**Foundational Labs:** [Lab 04](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-04-RAG-Application/README.md), [Lab 10](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-10-Document-Intelligence/README.md), [Lab 12](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-12-Evaluation-and-Monitoring/README.md)

## 1. Architecture
```mermaid
flowchart LR
  Blob["Blob Storage (PDFs)"] --> DI["Document Intelligence<br/>(prebuilt-layout Markdown)"]
  DI --> Chunk["Heading/Table Chunker + ACLs"]
  Chunk --> Emb["Embedding Model"]
  Emb --> Search["Azure AI Search<br/>(Hybrid + Semantic Ranker)"]
  User["Entra ID User"] --> API["FastAPI + DefaultAzureCredential"]
  API -->|Security Filter| Search
  Search --> LLM["Foundry LLM (temp=0.0)"]
  LLM --> Eval["Groundedness & Citation Check"]
```

## 2. End-to-End Implementation Checklist
1. **Ingestion:** Convert PDFs to Markdown (`prebuilt-layout`), strip headers/footers, chunk by heading (512–1024 tokens, 10–15% overlap), attach `allowed_groups` Entra IDs.
2. **Indexing:** Store `chunk_id`, `content`, `vector`, `source_uri`, `page`, `allowed_groups` in Azure AI Search with HNSW + Semantic Configuration.
3. **Retrieval:** Query with Hybrid Search (`k=50`) + Semantic Ranker (`top=5`) + OData security filter + `reranker_score >= 1.5` cutoff.
4. **Generation:** System prompt with strict `<context>` delimiters, `temperature=0.0`, and inline `[chunk_id]` citations.
5. **Evaluation:** Run `GroundednessEvaluator`, `RelevanceEvaluator`, and `RetrievalEvaluator` on 50 golden Q&A pairs before release.
