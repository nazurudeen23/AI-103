# Azure & Cloud Foundations for AI Engineers

**Module ID:** `FND.05` | **Scope:** Prerequisite Foundation (Supports Domain 1 & All Deployments)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Every AI-103 solution runs on Microsoft Azure infrastructure. You must understand **Subscriptions, Resource Groups, Regions, Microsoft Entra ID, Azure RBAC, Managed Identities, Azure Key Vault, Private Endpoints, Azure Monitor, and Cost Management**—especially because AI-103 heavily tests **keyless authentication** and **least-privilege security**.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Explain the Azure resource hierarchy (Tenant → Subscription → Resource Group → Resource).
- Choose **Regions** based on model availability, data residency, and latency.
- Implement **keyless authentication** using **Microsoft Entra ID**, **Managed Identities**, and **Azure RBAC**.
- Explain **Azure Key Vault** vs. **Managed Identity** and **Private Endpoints** for network isolation.
- Describe **Azure Monitor** and **Cost Management** for AI workloads.

---

## 3. Prerequisites

- Basic understanding of cloud computing concepts.

---

## 4. Detailed Conceptual Explanation

### Azure Resource Hierarchy
- **Microsoft Entra ID Tenant:** Your organization's identity directory.
- **Subscription:** Billing and quota boundary.
- **Resource Group:** Logical container for resources sharing a lifecycle (e.g., `rg-ai103-dev`). Deleting a Resource Group deletes all resources inside it (great for lab cleanup!).
- **Regions:** Geographic datacenter locations. *Crucial for AI-103:* Not all Foundry models or tiers (e.g., PTU, Sora, Content Understanding) are available in every region.

### Identity & Keyless Authentication (Exam Favorite!)
- **API Keys:** Shared secrets. If leaked, anyone can rack up charges. Should be avoided in production (or disabled via `disableLocalAuth`).
- **Managed Identity (System-assigned or User-assigned):** An Entra ID identity automatically managed by Azure for your compute (App Service, Container Apps, AKS, VM). **Zero passwords or secrets to rotate.**
- **Azure RBAC:** Grants least-privilege permissions (e.g., `Cognitive Services OpenAI User` or `Azure AI Developer`) to a Managed Identity or developer account.
- **Azure Key Vault:** Stores secrets/keys when a third-party API *requires* a key (e.g., external SaaS tool).

### Networking: Private Endpoints
A **Private Endpoint** gives an Azure PaaS service (Microsoft Foundry, Azure AI Search, Key Vault) a private IP inside your Virtual Network (VNet), disabling public internet access.

---

## 5. Technical Internals: `DefaultAzureCredential` Resolution Chain

```mermaid
flowchart LR
  App["Python App<br/>DefaultAzureCredential()"] --> Env["1. EnvironmentCredential<br/>(Service Principal env vars)"]
  Env -->|Not set| MI["2. ManagedIdentityCredential<br/>(In Azure: App Service / VM / ACA)"]
  MI -->|Not in Azure| CLI["3. AzureCliCredential<br/>(Local dev: az login)"]
  CLI --> Token["Entra ID Access Token"]
  Token --> Foundry["Microsoft Foundry Endpoint<br/>(RBAC Checked)"]
```

---

## 6. Architecture Diagram: Secure Production Azure AI Topology

```mermaid
flowchart TD
  User["User / Client"] --> App["App Service / Container Apps<br/>(System-Assigned Managed Identity)"]
  App -->|Private Endpoint + Entra Token| Foundry["Microsoft Foundry<br/>(Public Access Disabled)"]
  App -->|Private Endpoint + Entra Token| Search["Azure AI Search<br/>(RBAC Enabled)"]
  App -->|Private Endpoint + Entra Token| KV["Azure Key Vault<br/>(External API Secrets)"]
  Foundry --> Mon["Azure Monitor / Log Analytics"]
```

---

## 7. Azure Services Involved

- **Microsoft Entra ID** (authentication) & **Azure RBAC** (authorization).
- **Azure Key Vault** (secret/certificate management).
- **Azure Virtual Network & Private Link / Private Endpoints**.
- **Azure Monitor & Application Insights** (metrics, logs, distributed traces).
- **Azure Cost Management** (budgets, alerts, token/PTU spend tracking).

---

## 8. Real-World Examples

- **Local Development:** Developer runs `az login`; `DefaultAzureCredential()` uses `AzureCliCredential` seamlessly.
- **Production Deployment:** Same Python code is deployed to Azure Container Apps; `DefaultAzureCredential()` automatically uses the container's **Managed Identity** with zero code changes.

---

## 9. Python Implementation

Local-only check demonstrating how `DefaultAzureCredential` is wired without hardcoding any secrets (and safely handling missing `azure-identity` before Lab 01):

```python
import os

def get_auth_config() -> dict[str, str]:
    endpoint = os.getenv("PROJECT_ENDPOINT", "https://example.services.ai.azure.com/api/projects/demo")
    auth_mode = "DefaultAzureCredential (Keyless Entra ID)"
    return {"endpoint": endpoint, "auth_mode": auth_mode}

if __name__ == "__main__":
    print(get_auth_config())
```

---

## 10. Azure Portal Implementation

1. Open your **Microsoft Foundry** or **Azure AI Search** resource → **Access control (IAM)** → **Add role assignment**.
2. Assign least-privilege role (e.g., `Cognitive Services OpenAI User`, `Search Index Data Reader`) to the Managed Identity.
3. Under **Networking**, select **Disabled** for public access and add a **Private Endpoint**.

---

## 11. SDK/API Examples

```bash
# Authenticate locally for DefaultAzureCredential
az login
# Create a resource group
az group create --name rg-ai103-lab --location eastus2
```

---

## 12. Security and Cost Considerations

- **Least Privilege:** Never assign `Owner` or `Contributor` when a data-plane role like `Cognitive Services OpenAI User` suffices.
- **Cost Governance:** Set **Azure Budgets** with email/action-group alerts at 50%, 80%, and 100% of monthly spend.

---

## 13. Comparison with Related Technologies

| Mechanism | Secrets to Rotate? | Exam Recommendation | Use Case |
|---|---|---|---|
| **Managed Identity + RBAC** | No | **Preferred** for Azure-to-Azure | App calling Foundry, Search, Key Vault |
| **Service Principal (Client Secret)** | Yes | Avoid when Managed Identity works | External CI/CD (or use OIDC Federated Credentials) |
| **API Key** | Yes | Legacy / Local-auth disabled in prod | Quick prototypes only |

---

## 14. Common Mistakes

- Hardcoding API keys in `.py` files or committing `.env` to Git.
- Assigning `Cognitive Services Contributor` (control plane) when the app only needs inference (`Cognitive Services OpenAI User`, data plane).
- Forgetting that Private Endpoints require **Private DNS Zones** (`privatelink.cognitiveservices.azure.com`, etc.) to resolve private IPs.

---

## 15. Troubleshooting

- **`403 Forbidden` with `DefaultAzureCredential`:** Verify the user or Managed Identity has the data-plane RBAC role (`Cognitive Services OpenAI User` / `Azure AI User`), not just `Reader`! RBAC propagation can take 1–5 minutes.
- **`DefaultAzureCredential` hangs or fails locally:** Run `az login` and verify `az account show` points to the right subscription.

---

## 16. Examination Preparation

- *"Eliminate secrets / keys in code"* → **Managed Identity + `DefaultAzureCredential` + RBAC**.
- *"Keep AI traffic off the public internet"* → **Private Endpoint + Disable Public Network Access**.
- *"Store third-party API key securely"* → **Azure Key Vault** accessed via Managed Identity.

---

## 17. Practice Questions

### Beginner (5)
1. **Which Azure construct is a logical container for resources that share a deployment lifecycle?**
   - A) Resource Group
   - B) Availability Zone
   - C) Private DNS
   - D) Token
2. **Which identity service handles authentication in Azure?**
   - A) Azure Key Vault
   - B) Microsoft Entra ID
   - C) Azure Monitor
   - D) Azure AI Search
3. **What is the primary advantage of a Managed Identity?**
   - A) Unlimited free GPT-4o tokens
   - B) Azure manages credentials automatically—no secrets or keys in code
   - C) Disables HTTPS
   - D) Replaces Python
4. **Which service stores external API keys and certificates securely?**
   - A) Azure Key Vault
   - B) Azure Blob Storage (public)
   - C) Azure Translator
   - D) Speech SDK
5. **What does Azure RBAC control?**
   - A) Model temperature
   - B) Authorization—who can perform what actions on which Azure resources
   - C) Embedding dimensions
   - D) Python version

### Intermediate (5)
6. **Your Python app uses `DefaultAzureCredential()`. How does it authenticate when running locally vs. in Azure Container Apps?**
   - A) Local: `AzureCliCredential` (`az login`); Azure: `ManagedIdentityCredential`
   - B) It uses hardcoded passwords in both
   - C) It only works on Linux
   - D) It requires an API key in `.env`
7. **You assigned `Reader` on a Foundry resource to your app's Managed Identity, but inference calls fail with `403`. Why?**
   - A) `Reader` grants control-plane metadata read only, not data-plane inference; assign `Cognitive Services OpenAI User` (or `Azure AI User`)
   - B) `Reader` expires every 5 seconds
   - C) You must assign `Owner`
   - D) Private Endpoints block `Reader`
8. **Why should you disable local authentication (`disableLocalAuth = true`) in production?**
   - A) To force all callers to use Microsoft Entra ID / RBAC instead of shared API keys
   - B) To reduce token counts
   - C) To enable public internet access
   - D) To speed up `pip install`
9. **What is required alongside a Private Endpoint so your VNet resolves the service's FQDN to its private IP?**
   - A) Private DNS Zone
   - B) Public IP address
   - C) `temperature = 0`
   - D) Custom Speech model
10. **How can you quickly delete all temporary resources created during a hands-on lab?**
    - A) Delete the Resource Group containing the lab resources
    - B) Delete your entire Azure Subscription
    - C) Uninstall Python
    - D) Clear browser cache

### Advanced Scenario-Based (5)
11. **A bank requires that all traffic between its Python RAG API (on Azure Container Apps) and Microsoft Foundry + Azure AI Search never traverses the public internet, and no API keys may exist. What should you configure?**
    - A) System-assigned Managed Identity + RBAC + Private Endpoints (with Private DNS) + Public Network Access Disabled + `disableLocalAuth`
    - B) API keys stored in `config.json` + Public endpoints
    - C) Service Principal secret in GitHub + Public IP allowlist
    - D) `Reader` role only
12. **A CI/CD GitHub Actions workflow needs to deploy Foundry infrastructure without storing long-lived client secrets. What is the recommended pattern?**
    - A) Workload Identity Federation (OIDC) with an Entra ID App Registration / Managed Identity
    - B) Commit `az_secret.txt` to the repo
    - C) Use a developer's personal `az login` token
    - D) Disable Entra ID
13. **Your AI team notices a sudden 4× spike in Foundry spend over the weekend. Which Azure tools help investigate and prevent recurrence?**
    - A) Azure Cost Management (cost analysis + budget alerts) and Azure Monitor / Token usage metrics
    - B) Deleting the Resource Group immediately
    - C) Changing `top_p`
    - D) Switching to `git`
14. **Your application needs to call both Microsoft Foundry (Azure-native) and an external Stripe API (requires an API key). How should you authenticate to each?**
    - A) Managed Identity for Microsoft Foundry; Managed Identity → Azure Key Vault to retrieve the Stripe API key
    - B) Store both keys in `.env` in the Docker image
    - C) Use `DefaultAzureCredential` directly against Stripe
    - D) Disable HTTPS
15. **You want to deploy a newly released Foundry model, but the deployment fails with `ModelNotAvailableInRegion`. What is the cause?**
    - A) Foundation models and capacity tiers vary by Azure Region; check regional model availability and deploy in a supported region
    - B) Python 3.14 is incompatible
    - C) Key Vault is full
    - D) RBAC is missing

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **A** — Resource Groups group resources sharing a lifecycle.
2. **B** — Microsoft Entra ID is Azure's identity provider.
3. **B** — Managed Identities eliminate secret management in code.
4. **A** — Azure Key Vault securely stores secrets/keys/certs.
5. **B** — RBAC enforces fine-grained authorization.
6. **A** — `DefaultAzureCredential` chains environment → Managed Identity → Azure CLI.
7. **A** — `Reader` is control-plane metadata only; inference requires data-plane roles.
8. **A** — Disabling local auth enforces Entra ID / RBAC and blocks API key usage.
9. **A** — Private DNS Zones resolve FQDNs to private IPs inside the VNet.
10. **A** — Deleting the dedicated lab Resource Group cleanly removes all lab resources.
11. **A** — Combines keyless auth (MI + RBAC + disableLocalAuth) with network isolation (Private Endpoints).
12. **A** — OIDC Workload Identity Federation avoids long-lived secrets in CI/CD.
13. **A** — Cost Management budgets/alerts + Azure Monitor token metrics diagnose and cap spend.
14. **A** — Native Azure uses MI directly; external keys live in Key Vault accessed via MI.
15. **A** — Model availability is region-specific in Microsoft Foundry.

</details>

---

## 18. Official Microsoft References

- [Azure Identity & `DefaultAzureCredential` for Python](https://learn.microsoft.com/en-us/azure/developer/python/sdk/authentication-overview)
- [Network Security & Private Endpoints for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/configure-private-link)

---

## 19. Revision Summary

- **Keyless Auth:** `DefaultAzureCredential` + **Managed Identity** + **least-privilege RBAC** (`Cognitive Services OpenAI User`).
- **Network Isolation:** **Private Endpoints** + **Private DNS Zones** + disable public access.
- **Cleanup:** Always isolate labs in a dedicated **Resource Group** for easy deletion.
