# Lab 03: Generative AI Application & Reflection Loop

**Lab ID:** `LAB.03` | **Exam Objectives Covered:** `D2.1.01`–`D2.1.05`, `D2.1.09`, `D2.1.11`, `D2.1.18`–`D2.1.20`, `D2.3.01`–`D2.3.07`  
**Cost Protection:** Runs **100% locally (\$0)** in `--mode local` using deterministic mock model/reflection responses; optional `--mode azure` uses `AIProjectClient`.

## 1. Lab Objective
Build a Python generative AI workflow with structured JSON output, prompt parameterization (`temperature=0.0`), and a bounded 2-step self-critique/reflection loop.

## 2. Prerequisites
- [Lab 01](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/README.md) & [Prompt Engineering](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/02-Prompt-Engineering/Prompt-Engineering-and-Sampling.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  In["Support Ticket"] --> Gen["Draft JSON Classifier"]
  Gen --> Val["Schema & Policy Validator"]
  Val -->|Pass| Out["Validated JSON"]
  Val -->|Fail & Step < 2| Gen
```

## 4. Services Required
- Local Mode: None (\$0). Azure Mode: Microsoft Foundry Project + deployed LLM/SLM.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`; copy `.env.example` to `.env` for Azure mode.

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/genai_workflow.py --mode local
```

## 9. Expected Output
`{"category": "Billing", "urgency": "high", "summary": "Duplicate invoice charge"}`

## 10. Validation & 11. Negative Tests
Invalid JSON or unsupported `urgency` triggers bounded reflection retry and raises `ValueError` if max retries fail.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created in local mode.

## 14. Exam Objectives Covered
`D2.1.01`–`D2.1.05`, `D2.1.09`, `D2.1.11`, `D2.1.18`–`D2.1.20`, `D2.3.01`–`D2.3.07`
