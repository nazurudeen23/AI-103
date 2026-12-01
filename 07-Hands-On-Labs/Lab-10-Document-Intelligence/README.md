# Lab 10: Document Intelligence Layout, Confidence Gating, & Markdown Chunking

**Lab ID:** `LAB.10` | **Exam Objectives Covered:** `D5.1.14`, `D5.1.16`, `D5.1.17`, `D5.2.02`–`D5.2.06`, `D5.2.10`  
**Cost Protection:** Runs **100% locally (\$0)** simulating `prebuilt-layout` Markdown heading chunking and `prebuilt-invoice` confidence + subtotal reconciliation checks.

## 1. Lab Objective
Implement heading-aware Markdown chunking (preserving tables) and deterministic invoice validation (confidence threshold + math reconciliation).

## 2. Prerequisites
- [OCR & Layout Analysis](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/04-OCR-and-Layout/OCR-and-Layout-Analysis.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  MD["Layout Markdown"] --> Split["Heading-Aware Chunker<br/>(Tables Intact)"]
  Fields["Invoice Fields + Confidence"] --> Gate["Confidence >= 0.85 &<br/>Math Reconciliation"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Azure AI Document Intelligence (`azure-ai-documentintelligence`).

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/doc_intel_pipeline.py
```

## 9. Expected Output
Clean heading-scoped chunks + `AUTO_POST` or `HUMAN_REVIEW` validation status.

## 10. Validation & 11. Negative Tests
Low confidence (`< 0.85`) or subtotal mismatch triggers `HUMAN_REVIEW`.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D5.2.02`–`D5.2.06`, `D5.2.10`
