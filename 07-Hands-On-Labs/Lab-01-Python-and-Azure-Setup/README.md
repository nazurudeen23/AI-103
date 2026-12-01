# Lab 01: Python & Microsoft Foundry Setup

**Lab ID:** `LAB.01` | **Exam Objectives Covered:** `D1.2.01`, `D1.2.06`, `D2.1.21` (plus `FND.05`, `FND.06`)  
**Cost Protection:** Includes a **Local-Only Mock Mode** (`--mode local`, \$0 cost). Cloud mode requires an existing Microsoft Foundry project and incurs negligible metadata-read cost only if you deploy models later.

---

## 1. Lab Objective
Set up an isolated Python development environment, configure keyless authentication (`DefaultAzureCredential`), validate environment configuration safely with `.env.example`, and connect to a Microsoft Foundry project using `AIProjectClient` (`azure-ai-projects`).

## 2. Prerequisites
- Python 3.10+ (verified locally: `3.14.7`)
- [Azure & Cloud Foundations](file:///d:/research/AI-103/01-Foundations/Azure-Fundamentals/Azure-Foundations.md)
- [Python Foundations](file:///d:/research/AI-103/01-Foundations/Python-Fundamentals/Python-Fundamentals.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Dev["Developer Workstation<br/>(Python .venv + .env)"] -->|Local Mode| Mock["Mock Foundry Client<br/>($0 Cost Validation)"]
  Dev -->|Azure Mode: az login| Entra["Microsoft Entra ID<br/>(DefaultAzureCredential)"]
  Entra -->|RBAC Token| Foundry["Microsoft Foundry Project<br/>(AIProjectClient)"]
```

## 4. Services Required
- **Local Mode:** None (zero Azure resources).
- **Azure Mode (Optional):** Microsoft Foundry Resource + Project, Microsoft Entra ID user/identity with `Azure AI Developer` or `Cognitive Services OpenAI User` role.

## 5. Setup Instructions
```powershell
cd 07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 6. Configuration
Copy `.env.example` to `.env` (never commit `.env`):
```powershell
Copy-Item .env.example .env
```

## 7. Complete Implementation Code
See [src/foundry_setup_check.py](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/src/foundry_setup_check.py) and [tests/test_setup.py](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/tests/test_setup.py).

## 8. Execution Procedure
1. **Run unit tests (zero cloud cost):**
   ```powershell
   python -m unittest discover -s tests -v
   ```
2. **Run local-only validation:**
   ```powershell
   python src/foundry_setup_check.py --mode local
   ```
3. **Run live Azure Foundry check (only if you have provisioned a Foundry project and run `az login`):**
   ```powershell
   python src/foundry_setup_check.py --mode azure
   ```

## 9. Expected Output
```text
[OK] Mode: local
[OK] Endpoint format valid: https://example.services.ai.azure.com/api/projects/ai103-demo
[OK] Simulated deployments: ['gpt-4o-mini', 'text-embedding-3-small']
```

## 10. Validation Steps
- All `unittest` cases pass (`OK`).
- No secrets appear in `src/`, `tests/`, or `.env.example`.

## 11. Negative Test Cases
- Missing or malformed `PROJECT_ENDPOINT` (not starting with `https://`) raises `ValueError`.
- Running `--mode azure` without `az login` or missing `azure-ai-projects` fails with a clear actionable message.

## 12. Troubleshooting
- **`ValueError: PROJECT_ENDPOINT must start with https://`**: Check `.env` or environment variables.
- **`403 Forbidden` in Azure mode**: Assign `Azure AI Developer` RBAC role to your Entra user on the Foundry project and wait 2 minutes.

## 13. Cleanup Instructions
- **Local Mode:** No Azure resources created.
- **Azure Mode:** If you created a test Resource Group (`rg-ai103-lab01`), delete it when done:
  ```powershell
  az group delete --name rg-ai103-lab01 --yes --no-wait
  ```

## 14. Exam Objectives Covered
- `D1.2.01` Design Azure infrastructure for AI applications
- `D1.2.06` Configure Foundry projects
- `D2.1.21` Connect applications to Foundry projects
