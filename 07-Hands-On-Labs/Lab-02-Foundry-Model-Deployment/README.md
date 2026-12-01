# Lab 02: Microsoft Foundry Model Deployment & Capacity Planning

**Lab ID:** `LAB.02` | **Exam Objectives Covered:** `D1.1.01`–`D1.1.06`, `D1.2.03`–`D1.2.08`, `D1.3.01`–`D1.3.06`  
**Cost Protection:** Runs **100% locally (\$0)** in `--mode local`. Optional `--mode azure` lists existing deployments without creating billable PTUs.

---

## 1. Lab Objective
Build a Python deployment planner that recommends the optimal Microsoft Foundry deployment tier (`Standard`, `Data Zone Standard`, `Global Standard`, or `PTU`), estimates Tokens Per Minute (TPM) capacity, and optionally inspects live deployments via `AIProjectClient`.

## 2. Prerequisites
- [Lab 01: Python & Azure Setup](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/README.md)
- [Deployment Options & CI/CD](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/03-Deployment-and-CICD/Deployment-and-CICD.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Spec["Workload Spec<br/>(Residency, Latency SLA, Peak RPM)"] --> Planner["deployment_planner.py"]
  Planner --> Tier["Recommended Tier<br/>(Standard / Data Zone / Global / PTU)"]
  Planner --> TPM["Required TPM Quota"]
  Planner -->|--mode azure| Foundry["AIProjectClient.deployments.list()"]
```

## 4. Services Required
- **Local Mode:** None (\$0).
- **Azure Mode (Optional):** Existing Microsoft Foundry Project + `DefaultAzureCredential`.

## 5. Setup Instructions
```powershell
cd 07-Hands-On-Labs/Lab-02-Foundry-Model-Deployment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 6. Configuration
Copy `.env.example` to `.env` if using `--mode azure`.

## 7. Complete Implementation Code
See [src/deployment_planner.py](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-02-Foundry-Model-Deployment/src/deployment_planner.py) and [tests/test_deployment_planner.py](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-02-Foundry-Model-Deployment/tests/test_deployment_planner.py).

## 8. Execution Procedure
```powershell
python -m unittest discover -s tests -v
python src/deployment_planner.py --mode local
```

## 9. Expected Output
```text
{'deployment_tier': 'Provisioned Throughput (PTU) + Global Standard Spillover', 'model_class': 'LLM (e.g., gpt-4o)', 'estimated_tpm': 180000}
{'deployment_tier': 'Data Zone Standard (EU)', 'model_class': 'SLM (e.g., gpt-4o-mini / Phi-4)', 'estimated_tpm': 30000}
```

## 10. Validation Steps
- All `unittest` cases pass.
- TPM calculation matches `requests_per_minute * avg_tokens_per_request`.

## 11. Negative Test Cases
- `requests_per_minute <= 0` or invalid `residency` raises `ValueError`.

## 12. Troubleshooting
- **`ValueError: Unsupported residency`:** Use `single_region`, `eu_data_zone`, `us_data_zone`, or `global`.

## 13. Cleanup Instructions
No billable resources are created by this lab.

## 14. Exam Objectives Covered
`D1.1.01`–`D1.1.06`, `D1.2.03`–`D1.2.08`, `D1.3.01`–`D1.3.06`
