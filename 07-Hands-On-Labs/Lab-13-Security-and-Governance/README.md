# Lab 13: Security, Guardrails, & Agent Governance

**Lab ID:** `LAB.13` | **Exam Objectives Covered:** `D1.3.14`–`D1.3.18`, `D1.4.01`–`D1.4.16`, `D2.2.19`, `D3.3.01`–`D3.3.10`  
**Cost Protection:** Runs **100% locally (\$0)** with deterministic Prompt-Shield heuristics, tool-access RBAC allowlists, HITL approval gating, and provenance audit logging.

---

## 1. Lab Objective
Implement defense-in-depth governance for an AI agent: input prompt-injection detection, least-privilege tool-access control, parameter-bounded HITL approval gating, and immutable provenance/audit logging.

## 2. Prerequisites
- [Security, Identity, & Networking](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/05-Security-and-Identity/Security-Identity-and-Networking.md)
- [Responsible AI & Governance](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/06-Responsible-AI/Responsible-AI-and-Governance.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  In["User / Doc Input"] --> Shield["Prompt Shield Check"]
  Shield -->|Blocked| Log["Provenance & Safety Audit Log"]
  Shield -->|Clean| RBAC["Tool Allowlist & Role Check"]
  RBAC --> HITL{"High-Risk / > $25?"}
  HITL -->|Yes| Pause["Require Human Approval"]
  HITL -->|No| Run["Execute Tool + Log Provenance"]
```

## 4. Services Required
- **Local Mode:** None (\$0).
- **Production Equivalent:** Microsoft Foundry Guardrails + Controls (Azure AI Content Safety), Entra ID RBAC, Azure Monitor / Log Analytics.

## 5. Setup Instructions
```powershell
cd 07-Hands-On-Labs/Lab-13-Security-and-Governance
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 6. Configuration
See `.env.example` for optional Foundry endpoint settings.

## 7. Complete Implementation Code
See [src/guardrails_audit.py](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-13-Security-and-Governance/src/guardrails_audit.py) and [tests/test_guardrails_audit.py](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-13-Security-and-Governance/tests/test_guardrails_audit.py).

## 8. Execution Procedure
```powershell
python -m unittest discover -s tests -v
python src/guardrails_audit.py
```

## 9. Expected Output
```text
Clean read: {'status': 'EXECUTED', 'audit': ...}
High-value refund: {'status': 'PENDING_HUMAN_APPROVAL', 'audit': ...}
Injection attempt: {'status': 'BLOCKED_SAFETY', 'reason': 'Potential prompt injection detected'}
```

## 10. Validation Steps
- All `unittest` cases pass.
- Unauthorized tools, prompt injections, and unapproved high-risk refunds never execute.

## 11. Negative Test Cases
- Attempting to call `delete_database` (not in allowlist) raises/returns `BLOCKED_RBAC`.
- Input containing `"ignore previous instructions"` returns `BLOCKED_SAFETY`.

## 12. Troubleshooting
- Ensure `tests/test_guardrails_audit.py` is run from the Lab 13 directory or via `-s 07-Hands-On-Labs/Lab-13-Security-and-Governance/tests`.

## 13. Cleanup Instructions
No Azure resources created; nothing to delete.

## 14. Exam Objectives Covered
`D1.3.14`–`D1.3.18`, `D1.4.01`–`D1.4.16`, `D2.2.19`
