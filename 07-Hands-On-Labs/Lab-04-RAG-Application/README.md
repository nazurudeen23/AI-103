# Lab 04: Enterprise RAG Application (Hybrid Search & Grounded Citations)

**Lab ID:** `LAB.04` | **Exam Objectives Covered:** `D1.1.07`, `D1.1.08`, `D1.1.11`, `D1.1.14`, `D1.3.11`–`D1.3.13`, `D2.1.06`–`D2.1.08`, `D5.1.01`, `D5.1.05`–`D5.1.09`, `D5.1.15`, `D5.1.18`  
**Cost Protection:** Runs **100% locally (\$0)** with an in-memory chunker, BM25 + cosine hybrid scorer, security-trimming filter, and citation verifier.

## 1. Lab Objective
Implement a complete RAG pipeline: layout-aware chunking with overlap, hybrid retrieval (keyword + vector), Entra group security trimming, grounded prompt construction, and citation verification.

## 2. Prerequisites
- [RAG Architecture & Implementation](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/03-RAG/RAG-Architecture-and-Implementation.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Docs["Policy Docs"] --> Chunk["Chunker (Overlap)"]
  Chunk --> Index["Hybrid Index<br/>(BM25 + Vector + ACLs)"]
  Query["User Query + Groups"] --> Index
  Index --> TopK["Top-K Security-Trimmed Chunks"]
  TopK --> Prompt["Grounded Prompt + Citations"]
```

## 4. Services Required
Local Mode: None (\$0). Production Equivalent: Azure AI Search + Microsoft Foundry.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/rag_pipeline.py
```

## 9. Expected Output
Grounded answer citing `[doc-pto-1]` while filtering out restricted HR salary chunks.

## 10. Validation & 11. Negative Tests
- Unauthorized user group cannot retrieve `["HR-Admin"]` chunks.
- Citation verifier rejects fabricated `[doc-fake]` references.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D2.1.06`–`D2.1.08`, `D5.1.05`–`D5.1.09`
