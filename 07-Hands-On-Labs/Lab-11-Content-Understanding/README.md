# Lab 11: Azure Content Understanding Analyzer & Dual Outputs

**Lab ID:** `LAB.11` | **Exam Objectives Covered:** `D2.2.13`, `D3.2.12`–`D3.2.18`, `D5.1.02`–`D5.1.04`, `D5.2.01`, `D5.2.08`–`D5.2.14`  
**Cost Protection:** Runs **100% locally (\$0)** validating Content Understanding analyzer schemas and projecting dual outputs (Markdown for RAG + compact JSON for Agents).

## 1. Lab Objective
Define a Content Understanding `fieldSchema` (`extract`, `generate`, `classify`), validate schema definitions, and transform analyzer outputs into RAG-compatible Markdown and Agent-compatible compact JSON.

## 2. Prerequisites
- [Azure Content Understanding Documents](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/06-Content-Understanding/Content-Understanding-Documents.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Schema["Analyzer fieldSchema"] --> Val["Schema Validator"]
  Result["Analyzer Result"] --> RAG["Markdown -> AI Search"]
  Result --> Agent["Compact JSON -> Foundry Agent"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Azure Content Understanding in Foundry Tools.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/content_understanding_lab.py
```

## 9. Expected Output
Validated analyzer schema + compact agent JSON (stripping verbose spans) + Markdown string.

## 10. Validation & 11. Negative Tests
Unsupported field `method` (anything outside `extract`, `generate`, `classify`) raises `ValueError`.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D3.2.12`, `D3.2.17`, `D3.2.18`, `D5.2.08`–`D5.2.14`
