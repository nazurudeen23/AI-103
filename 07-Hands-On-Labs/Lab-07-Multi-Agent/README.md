# Lab 07: Multi-Agent Orchestration & Hybrid Rules Engine

**Lab ID:** `LAB.07` | **Exam Objectives Covered:** `D2.2.16`–`D2.2.18`, `D2.3.13`–`D2.3.16`  
**Cost Protection:** Runs **100% locally (\$0)** with an async Supervisor + SLM Router + Specialist Agents + Deterministic Rules Engine.

## 1. Lab Objective
Implement a hybrid multi-agent pipeline combining SLM triage, parallel specialist execution (`asyncio.gather`), bounded handoffs, and a deterministic Python rules engine.

## 2. Prerequisites
- [Multi-Agent Orchestration](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/07-Multi-Agent-Systems/Multi-Agent-Orchestration.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  In["Loan Request"] --> Router["SLM Router"]
  Router --> Par["Parallel Specialists<br/>(Income + Credit)"]
  Par --> Rules["Deterministic Rules Engine<br/>(Exact DTI Check)"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Microsoft Foundry Agent Service / Microsoft Agent Framework.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/multi_agent_hybrid.py
```

## 9. Expected Output
`{'decision': 'AUTO_APPROVED', 'dti_ratio': 0.28}`

## 10. Validation & 11. Negative Tests
DTI > 0.43 triggers `HUMAN_REVIEW_REQUIRED`; `max_handoffs` prevents infinite loops.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D2.2.16`–`D2.2.18`, `D2.3.13`–`D2.3.16`
