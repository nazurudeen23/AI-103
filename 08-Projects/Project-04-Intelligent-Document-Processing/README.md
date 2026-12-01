# Project 04: Intelligent Document Processing (IDP) Pipeline

**Objectives Integrated:** `D5.1.01`, `D5.1.14`–`D5.1.19`, `D5.2.01`–`D5.2.14`, `D4.1.01`–`D4.1.05`, `D4.1.15`  
**Foundational Labs:** [Lab 10](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-10-Document-Intelligence/README.md), [Lab 11](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-11-Content-Understanding/README.md)

## 1. Architecture
```mermaid
flowchart LR
  PDF["Scanned PDFs & Forms"] --> CU["Content Understanding /<br/>Document Intelligence"]
  CU --> MD["RAG Markdown -> AI Search"]
  CU --> JSON["Compact JSON -> Deterministic Validator"]
  JSON -->|Conf >= 0.85 & Math OK| ERP["Auto-Post + Audit Log"]
  JSON -->|Low Conf / Mismatch| Review["Human Review Queue"]
```

## 2. End-to-End Implementation Checklist
1. **Extraction:** Configure Content Understanding analyzer (`extract`, `generate`, `classify`) or Document Intelligence `prebuilt-layout` / `prebuilt-invoice`.
2. **Dual Projection:** Emit heading-chunked Markdown for RAG and compact JSON (stripping word polygons) for Agents/ERP.
3. **Validation Gate:** Enforce confidence thresholds (`>= 0.85`) and deterministic math/format checks before downstream automation.
