# Lab 06: Stateful AI Agent with Memory & HITL Approval

**Lab ID:** `LAB.06` | **Exam Objectives Covered:** `D1.1.09`, `D1.1.12`, `D1.2.02`, `D1.2.05`, `D1.4.12`, `D1.4.13`, `D1.4.16`, `D2.2.01`–`D2.2.05`, `D2.2.08`–`D2.2.10`, `D2.2.12`, `D2.2.19`–`D2.2.21`  
**Cost Protection:** Runs **100% locally (\$0)** with thread ownership verification, sliding-window memory, and HITL approval gating.

## 1. Lab Objective
Build a stateful agent runtime that tracks threads per authenticated user, enforces `max_steps`, compresses long conversation history, and pauses on high-risk actions for human approval.

## 2. Prerequisites
- [Foundry Agents & Memory](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/05-Agents/Foundry-Agents-and-Memory.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  User["Authenticated User"] --> Auth["Thread Ownership Check"]
  Auth --> Mem["Windowed Thread Memory"]
  Mem --> Loop["Bounded Agent Loop (max_steps)"]
  Loop -->|High Risk| HITL["Human Approval Gate"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Microsoft Foundry Agent Service + Cosmos DB / AI Search.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/agent_runtime.py
```

## 9. Expected Output
Authorized user appends messages to their thread; unauthorized user access raises `PermissionError`.

## 10. Validation & 11. Negative Tests
- Cross-user thread access raises `PermissionError`.
- History automatically trims to `max_turns`.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D2.2.01`–`D2.2.05`, `D2.2.09`, `D2.2.19`–`D2.2.21`
