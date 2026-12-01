# Deployment Options & CI/CD Lifecycle (Objectives D1.2.03 – D1.2.05, D1.2.07, D1.2.08)

**Domain:** 1 — Plan and manage an Azure AI solution (25–30%)  
**Subdomain:** 1.2 Set up AI solutions in Foundry  
**Objectives Covered:** `D1.2.03`, `D1.2.04`, `D1.2.05`, `D1.2.07`, `D1.2.08`  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Deploying an AI model or agent in production is not a one-time click. You must choose the right **deployment type** (Standard pay-per-token, Global Standard, Data Zone Standard, or Provisioned Throughput Units — PTU), configure **agent deployments**, and automate **CI/CD** across Dev → Staging → Prod with automated quality/safety evaluation gates (**LLMOps / GenAIOps**).

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Select among **Standard**, **Global Standard**, **Data Zone Standard**, and **Provisioned Throughput (PTU)** deployments (`D1.2.03`).
- Configure **model deployments** (versioning, capacity/TPM, content filters) (`D1.2.04`).
- Configure **agent deployments** (prompt agents vs. hosted containerized agents) (`D1.2.05`).
- Implement **CI/CD integration** and **environment lifecycle management** for Foundry projects (`D1.2.07`, `D1.2.08`).

---

## 3. Prerequisites

- [Azure Infrastructure & Foundry Project Setup](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/02-Azure-Infrastructure/Azure-AI-Infrastructure.md) (`D1.2.01`, `D1.2.06`)

---

## 4. Detailed Conceptual Explanation

### Model Deployment Options (`D1.2.03`, `D1.2.04`)
1. **Standard (Regional Pay-As-You-Go):** Billed per token; data processed in your chosen Azure region.
2. **Global Standard:** Billed per token; routes dynamically across global Microsoft datacenters for **maximum TPM quota and availability** (best when regional data residency is not strictly required).
3. **Data Zone Standard:** Routes within a geographic boundary (e.g., **US** or **EU** Data Zone) for higher throughput while respecting regional compliance.
4. **Provisioned Throughput (PTU / Provisioned Managed):** Reserved dedicated model capacity for **predictable, guaranteed latency** and high-volume steady workloads (billed hourly/monthly commitment).
5. **Serverless API vs. Managed Compute (Model Catalog):** Open-weights models (Llama, Mistral, Phi) can be deployed as **Pay-per-token Serverless APIs** or on **Managed Compute VMs** (when you need custom weights/fine-tuning or strict VNet isolation).

### Agent Deployment Options (`D1.2.05`)
- **Prompt Agents (Foundry Agent Service):** Declarative configuration (instructions, model deployment, attached tools/knowledge) hosted by Microsoft Foundry.
- **Hosted / Containerized Agents:** Custom code (e.g., Microsoft Agent Framework / LangGraph / FastAPI) packaged as a container and deployed to Azure Container Apps / Foundry managed hosting for full custom orchestration control.

### CI/CD & GenAIOps Lifecycle (`D1.2.07`, `D1.2.08`)
Unlike traditional software, AI apps have **prompts, model versions, and retrieval indexes** that can regress silently. A production CI/CD pipeline (GitHub Actions / Azure DevOps):
1. Runs unit tests + **automated AI evaluations** (groundedness, relevance, safety) on a golden dataset in **Dev/Staging**.
2. Blocks promotion to **Prod** if quality or safety scores drop below thresholds.
3. Uses **OIDC Workload Identity Federation** (keyless) to deploy Bicep/Terraform + updated prompts/agents.

---

## 5. Technical Internals: GenAIOps CI/CD Pipeline

```mermaid
flowchart LR
  PR["Git Push / PR<br/>(Code + Prompts + Eval Dataset)"] --> UT["Unit Tests<br/>(Mocked SDKs)"]
  UT --> DeployStg["Deploy to Staging Foundry Project<br/>(OIDC Keyless Auth)"]
  DeployStg --> Eval["Run Foundry Evaluators<br/>(Groundedness, Relevance, Safety)"]
  Eval -->|Pass >= Threshold| Gate["Manual / Automated Approval"]
  Eval -->|Fail| Block["Block Merge & Alert"]
  Gate --> DeployProd["Promote to Prod Foundry Project"]
```

---

## 6. Architecture Diagram: Deployment Tier Selection

```mermaid
flowchart TD
  Start["Choose Model Deployment Type"] --> Q1{"Strict Predictable<br/>Latency & High Steady Volume?"}
  Q1 -->|Yes| PTU["Provisioned Throughput (PTU)"]
  Q1 -->|No (Variable Traffic)| Q2{"Strict Regional / Geo<br/>Data Residency?"}
  Q2 -->|Single Region| Reg["Standard (Regional)"]
  Q2 -->|US / EU Boundary| DZ["Data Zone Standard"]
  Q2 -->|Global OK| Glob["Global Standard<br/>(Highest Quota)"]
```

---

## 7. Azure Services Involved

- **Microsoft Foundry** (Model Deployments, Agent Service, Evaluations)
- **GitHub Actions / Azure DevOps** (CI/CD pipelines with OIDC)
- **Azure Container Registry & Container Apps** (Hosted agent containers)
- **Bicep / Terraform** (Infrastructure as Code)

---

## 8. Real-World Examples

- **EU Bank:** Uses **Data Zone Standard (EU)** for variable traffic, or **Regional PTU** for its 24/7 high-volume customer contact center.
- **CI/CD Prompt Update:** Changing a system prompt triggers a GitHub Action that runs 100 golden test cases through Foundry evaluators before deploying to Prod.

---

## 9. Python Implementation

See [Lab 02: Foundry Model Deployment](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-02-Foundry-Model-Deployment/README.md) (`src/deployment_planner.py`) for an executable Python tool that selects deployment tiers and estimates TPM/PTU requirements.

---

## 10. Azure Portal Implementation

In **Microsoft Foundry** → **Models + endpoints** → **Deploy model**:
1. Choose model & version (set **Auto-update** policy carefully—pin exact versions in Prod!).
2. Select **Deployment type** (`Global Standard`, `Data Zone Standard`, `Standard`, or `Provisioned`).
3. Set **Tokens Per Minute (TPM)** capacity slider and attach a **Content Filter**.

---

## 11. SDK/API Examples

```bash
# Example Azure CLI deployment command structure (verify model/version in your region)
az cognitiveservices account deployment create \
  --name my-foundry-resource \
  --resource-group rg-ai103-dev \
  --deployment-name gpt-4o-mini-prod \
  --model-name gpt-4o-mini \
  --model-version "2024-07-18" \
  --model-format OpenAI \
  --sku-capacity 50 \
  --sku-name "GlobalStandard"
```

---

## 12. Security and Cost Considerations

- **PTU vs. Pay-As-You-Go:** PTUs save money only at sustained high utilization; idle PTUs still cost money 24/7.
- **Pin Model Versions in Prod:** Enabling automatic minor-version upgrades in Prod can change prompt behavior overnight; test new versions in Staging first.

---

## 13. Comparison with Related Technologies

| Deployment Type | Billing | Data Residency | Latency SLA | Best For |
|---|---|---|---|---|
| **Standard** | Per token | Single Azure Region | Best-effort | Regional compliance, moderate traffic |
| **Data Zone Standard** | Per token | US or EU boundary | Best-effort | High quota + geo compliance |
| **Global Standard** | Per token | Global Azure | Best-effort | Max quota, non-residency-bound apps |
| **Provisioned (PTU)** | Reserved capacity | Single Region / Geo | **Guaranteed / Predictable** | High steady volume, strict SLAs |

---

## 14. Common Mistakes

- Leaving `Auto-upgrade` enabled on Production model deployments without regression testing.
- Purchasing PTUs for a spiky internal app used only 2 hours/day.
- Promoting prompt edits directly to Prod without running evaluation datasets in CI/CD.

---

## 15. Troubleshooting

- **Model version retired:** Monitor Azure deprecation notices; deploy the replacement version side-by-side in Staging, run evals, and cut over.
- **`InsufficientQuota` during deployment:** Check regional quota in Foundry Management Center or switch to `Global Standard` / `Data Zone Standard`.

---

## 16. Examination Preparation

- *"Guaranteed latency + high steady throughput"* → **Provisioned Throughput (PTU)**.
- *"Keep data in EU while maximizing token quota"* → **Data Zone Standard (EU)**.
- *"Prevent prompt regressions before Prod"* → **CI/CD with automated Foundry evaluation gates**.

---

## 17. Practice Questions

### Beginner (5)
1. **Which deployment type reserves dedicated capacity for predictable latency?**
   - A) Provisioned Throughput (PTU)
   - B) Free Tier
   - C) Standard Pay-As-You-Go
   - D) Local `.venv`
2. **Which deployment type provides the highest token-per-minute quota when regional residency is not required?**
   - A) Global Standard
   - B) Single-node VM
   - C) Localhost
   - D) Offline batch
3. **What does Data Zone Standard guarantee?**
   - A) Data processing stays within a specified geographic boundary (e.g., US or EU)
   - B) Zero cost
   - C) No RBAC needed
   - D) Unlimited context window
4. **Why pin a specific model version in Production?**
   - A) To prevent unexpected behavior changes from automatic model updates
   - B) To disable logging
   - C) To bypass quotas
   - D) To increase temperature
5. **What is the role of CI/CD in Foundry projects?**
   - A) Automate testing, evaluation gates, and promotion across Dev, Staging, and Prod
   - B) Manually edit Prod prompts in the browser
   - C) Replace Python
   - D) Delete Resource Groups

### Intermediate (5)
6. **A European healthcare app must keep all inference processing inside the EU, has variable traffic, and needs higher throughput than a single EU region provides. Which deployment type fits?**
   - A) Data Zone Standard (EU)
   - B) Global Standard
   - C) Regional PTU
   - D) Unmanaged local GPU
7. **When should you choose a Hosted/Containerized Agent over a declarative Prompt Agent?**
   - A) When you need custom Python orchestration logic, bespoke middleware, or third-party agent frameworks
   - B) When you only need a simple system prompt + Search tool
   - C) When you want zero code
   - D) Never
8. **How should GitHub Actions authenticate to Azure to deploy Foundry updates securely?**
   - A) OIDC Workload Identity Federation (keyless)
   - B) Hardcoded subscription admin password
   - C) Developer's personal `az login` cache
   - D) Public anonymous access
9. **What should block a CI/CD deployment of a new system prompt to Production?**
   - A) Automated evaluation scores (groundedness, relevance, or safety) dropping below defined thresholds
   - B) A change in comment whitespace
   - C) High unit test pass rate
   - D) Using `DefaultAzureCredential`
10. **Your app experiences spiky traffic: 0 requests at night, 500k tokens/hour for 1 hour at noon. Which billing model is most cost-effective?**
    - A) Pay-as-you-go (`Global Standard` / `Data Zone Standard` / `Standard`) with spillover/rate handling rather than 24/7 PTUs
    - B) 24/7 Dedicated PTUs sized for the 1-hour peak
    - C) Pretraining a new model
    - D) Manual scaling

### Advanced Scenario-Based (5)
11. **A global SaaS product has steady 24/7 traffic of 2,000 requests/minute and an SLA requiring P95 latency under 800 ms. Standard deployments suffer occasional noisy-neighbor latency spikes. What should you recommend?**
    - A) Provisioned Throughput (PTU) sized for baseline steady load, optionally with Standard spillover for rare bursts
    - B) Increase `temperature` to 1.0
    - C) Switch to `Global Standard` without SLA guarantees
    - D) Disable content filters
12. **Microsoft announces a model version retirement in 60 days. What is the safest lifecycle migration process?**
    - A) Deploy the new model version in Staging, run your golden evaluation suite to tune prompts if needed, then update Prod deployment/routing
    - B) Wait until the retirement date and let Prod fail
    - C) Force auto-upgrade in Prod without testing
    - D) Delete the Foundry Project
13. **You deploy a Fine-Tuned Llama model on Managed Compute, and costs are unexpectedly high over the weekend. Why?**
    - A) Managed Compute bills for underlying GPU VM uptime 24/7 regardless of token traffic (unlike Serverless pay-per-token)
    - B) Fine-tuning runs every Sunday automatically
    - C) Key Vault charges per token
    - D) `DefaultAzureCredential` costs hourly
14. **A team wants zero-downtime blue/green rollouts when updating agent instructions and tools. How do you design the deployment lifecycle?**
    - A) Version agent configurations/containers, validate in Staging with automated evals, and shift traffic via APIM or Container Apps revisions
    - B) Edit the live Prod agent directly in the portal
    - C) Restart the Azure Subscription
    - D) Delete the old agent before creating the new one
15. **Your CI/CD pipeline runs 500 LLM evaluation tests on every pull request, making PRs take 25 minutes and cost $40 each. How do you optimize the lifecycle?**
    - A) Run fast unit tests + a small smoke eval set (e.g., 20–30 critical cases) on PRs, and run the full 500-case eval suite nightly or pre-Prod release
    - B) Delete all evaluations
    - C) Run evaluations in Prod only
    - D) Set `max_tokens=1`

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **A** — PTUs reserve dedicated throughput for predictable latency.
2. **A** — Global Standard aggregates global capacity for highest quota.
3. **A** — Data Zone Standard keeps processing within US or EU boundaries.
4. **A** — Pinning prevents surprise behavior shifts in Prod.
5. **A** — CI/CD automates testing, eval gates, and multi-environment promotion.
6. **A** — Data Zone Standard (EU) balances EU residency with higher variable throughput.
7. **A** — Hosted/containerized agents give full code-level orchestration control.
8. **A** — OIDC Workload Identity Federation is keyless and secure.
9. **A** — Eval regressions (groundedness/safety) must gate Prod promotion.
10. **A** — Pay-as-you-go avoids paying 24/7 for idle PTUs during spiky traffic.
11. **A** — PTU for steady baseline + Standard spillover meets strict latency SLAs cost-effectively.
12. **A** — Side-by-side Staging evaluation ensures safe version migration.
13. **A** — Managed Compute bills for VM uptime 24/7, even at zero traffic.
14. **A** — Versioned revisions + Staging evals + traffic shifting enable zero-downtime rollouts.
15. **A** — Tiered evals (fast PR smoke + full pre-release suite) balance speed, cost, and quality.

</details>

---

## 18. Official Microsoft References

- [Deployment Types in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/deployments-overview)
- [Continuous Integration & Deployment (GenAIOps) in Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ci-cd-overview)

---

## 19. Revision Summary

- **Deployment Types:** `Standard` (regional), `Data Zone` (US/EU), `Global Standard` (max quota), `PTU` (guaranteed latency).
- **Agents:** Prompt Agents (managed) vs. Hosted/Containerized Agents (custom code).
- **CI/CD:** Pin Prod versions, use OIDC auth, and gate promotion with **automated evaluations**.
