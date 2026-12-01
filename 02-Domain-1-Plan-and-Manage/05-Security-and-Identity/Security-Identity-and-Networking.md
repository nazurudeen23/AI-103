# Security, Identity, & Private Networking (Objectives D1.3.14 – D1.3.18)

**Domain:** 1 — Plan and manage an Azure AI solution (25–30%)  
**Subdomain:** 1.3 Manage, monitor, and secure AI systems  
**Objectives Covered:** `D1.3.14`, `D1.3.15`, `D1.3.16`, `D1.3.17`, `D1.3.18`  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Enterprise AI solutions handle proprietary documents, PII, and powerful agent tools. Microsoft AI-103 expects you to replace static API keys and public endpoints with **Managed Identities**, **keyless Entra ID authentication**, **Private Endpoints**, and **least-privilege RBAC**.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Implement **Managed Identities** (system-assigned and user-assigned) (`D1.3.14`).
- Configure **private networking** (VNet, Private Endpoints, Private DNS, disabling public access) (`D1.3.15`).
- Implement **keyless authentication** (`DefaultAzureCredential` + `disableLocalAuth`) (`D1.3.16`).
- Configure **role-based access control (RBAC)** and **least-privilege security** across Foundry, Search, and Storage (`D1.3.17`, `D1.3.18`).

---

## 3. Prerequisites

- [Azure & Cloud Foundations](file:///d:/research/AI-103/01-Foundations/Azure-Fundamentals/Azure-Foundations.md) (`FND.05`)

---

## 4. Detailed Conceptual Explanation

### Managed Identities (`D1.3.14`)
- **System-Assigned MI:** Lifecycle tied 1:1 to a single Azure resource (e.g., an Azure Container App or Foundry resource). Deleted automatically when the resource is deleted.
- **User-Assigned MI:** Standalone Azure resource that can be shared across multiple compute instances (useful when pre-provisioning RBAC before compute is deployed).

### Keyless Authentication (`D1.3.16`)
1. Code uses `DefaultAzureCredential()` (no `api_key` in `.env` or code).
2. Resource sets **`disableLocalAuth = true`** (disables API keys at the control plane so even if someone tries to use a key, Azure rejects it).

### Private Networking (`D1.3.15`)
- Disable **Public network access** on Microsoft Foundry, Azure AI Search, Storage, and Key Vault.
- Create **Private Endpoints** inside a VNet subnet + link **Private DNS Zones** (`privatelink.cognitiveservices.azure.com`, `privatelink.search.windows.net`, `privatelink.blob.core.windows.net`).
- Enable **"Allow trusted Microsoft services"** only where required (e.g., for Search Indexer accessing Storage).

### Least-Privilege RBAC (`D1.3.17`, `D1.3.18`)
Never grant `Owner` or `Contributor` to an application runtime:
- **Foundry / OpenAI Inference:** `Cognitive Services OpenAI User` or `Azure AI User` (data-plane inference only; cannot delete deployments).
- **Azure AI Search Querying:** `Search Index Data Reader` (read-only queries; cannot modify indexes).
- **Azure Storage Reading:** `Storage Blob Data Reader`.

---

## 5. Technical Internals: Zero-Trust AI Network & Identity Flow

```mermaid
flowchart LR
  subgraph VNet["Azure Virtual Network"]
    ACA["Container App<br/>(Managed Identity)"] -->|1. Request Token| IMDS["Entra ID / IMDS"]
    IMDS -->|2. JWT Access Token| ACA
    ACA -->|3. HTTPS over Private IP| PE_F["Private Endpoint<br/>(Foundry)"]
    ACA -->|3. HTTPS over Private IP| PE_S["Private Endpoint<br/>(AI Search)"]
  end
  PE_F --> Foundry["Microsoft Foundry<br/>(Public Access: Disabled<br/>Local Auth: Disabled)"]
  PE_S --> Search["Azure AI Search<br/>(RBAC Only)"]
```

---

## 6. Architecture Diagram: Document-Level Access Control in RAG

```mermaid
flowchart TD
  User["Entra ID User<br/>(Group: Finance)"] --> App["RAG App"]
  App -->|Filter: group_ids in ['Finance']| Search["Azure AI Search<br/>(Security-Trimmed Index)"]
  Search -->|Only Finance Chunks| LLM["Foundry LLM"]
```

---

## 7. Azure Services Involved

- **Microsoft Entra ID** & **Azure RBAC**
- **Azure Virtual Network**, **Private Link / Private Endpoints**, **Private DNS Zones**
- **Microsoft Foundry**, **Azure AI Search**, **Azure Storage**, **Azure Key Vault**

---

## 8. Real-World Examples

- **Financial RAG:** Employees in Engineering must never see HR compensation documents retrieved by the same RAG index. Solution: Store Entra Group IDs as metadata on search chunks and apply an OData security filter (`search.in(group_ids, ...)`) per user token.

---

## 9. Python Implementation

See [Lab 01](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/README.md) and [Lab 13](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-13-Security-and-Governance/README.md) for keyless `DefaultAzureCredential` and RBAC enforcement patterns.

---

## 10. Azure Portal Implementation

1. Resource → **Keys and Endpoint** / **Identity** → Disable Local Auth (`disableLocalAuth`) via Azure Policy or Bicep/CLI.
2. Resource → **Networking** → **Firewalls and virtual networks** → **Disabled** + **Private endpoint connections** → **+ Private endpoint**.
3. Resource → **Access control (IAM)** → Assign minimal data-plane role to the Managed Identity.

---

## 11. SDK/API Examples

```bash
# Disable local API key authentication on an Azure AI / Cognitive Services account
az cognitiveservices account update \
  --name my-foundry-resource \
  --resource-group rg-ai103-prod \
  --custom-domain my-foundry-resource \
  --api-properties '{"disableLocalAuth": true}'
```

---

## 12. Security and Cost Considerations

- **Private Endpoints** incur small hourly + per-GB data-processing charges, but are mandatory for regulated enterprise workloads.
- **Document-Level Security (ACL Trimming):** RBAC on the Search service protects the *service*, whereas **security filters** on index queries protect *which documents* a specific end-user can retrieve.

---

## 13. Comparison with Related Technologies

| Choice | System-Assigned MI | User-Assigned MI |
|---|---|---|
| **Lifecycle** | Tied to 1 resource (auto-deleted) | Independent resource (reusable) |
| **Best For** | Single app / Foundry resource | Multiple instances sharing identical RBAC |

---

## 14. Common Mistakes

- Leaving `disableLocalAuth = false` while thinking the app is "keyless" (API keys still work if leaked!).
- Forgetting Private DNS Zones when enabling Private Endpoints, causing apps to resolve public IPs and get blocked (`403` / firewall error).
- Relying on LLM system prompts ("don't show HR docs to engineers") instead of **Azure AI Search security filters**.

---

## 15. Troubleshooting

- **`AuthorizationPermissionMismatch` (403):** Missing data-plane RBAC role (`Cognitive Services OpenAI User` or `Search Index Data Reader`).
- **`PublicNetworkAccessDisabled` error:** Caller is outside the VNet or Private DNS is misconfigured.

---

## 16. Examination Preparation

- *"Ensure API keys cannot be used at all"* → **`disableLocalAuth = true`** + **Managed Identity / Entra ID**.
- *"Ensure User A cannot retrieve User B's confidential PDFs in RAG"* → **Security-trimmed Azure AI Search filters** (using Entra user/group IDs), NOT prompt instructions.
- *"Keep all Foundry + Search traffic off the internet"* → **Private Endpoints + Private DNS + Disable Public Access**.

---

## 17. Practice Questions

### Beginner (5)
1. **Which authentication method eliminates storing API keys in `.env` or Key Vault for Azure-to-Azure calls?**
   - A) Managed Identity + Microsoft Entra ID
   - B) Hardcoded key in Python
   - C) Query-string token
   - D) HTTP Basic Auth
2. **What does setting `disableLocalAuth = true` do?**
   - A) Disables API-key authentication so only Microsoft Entra ID tokens are accepted
   - B) Disables HTTPS
   - C) Deletes all models
   - D) Turns off logging
3. **Which RBAC role grants read-only query access to an Azure AI Search index?**
   - A) `Search Index Data Reader`
   - B) `Owner`
   - C) `Contributor`
   - D) `Billing Reader`
4. **What is the difference between System-Assigned and User-Assigned Managed Identity?**
   - A) System-Assigned is tied 1:1 to a resource's lifecycle; User-Assigned is an independent resource shareable across multiple resources
   - B) User-Assigned uses passwords
   - C) System-Assigned is only for local Python
   - D) No difference
5. **What does a Private Endpoint provide?**
   - A) A private IP inside your VNet for an Azure PaaS service
   - B) Free TPM quota
   - C) Automatic prompt engineering
   - D) Public internet exposure

### Intermediate (5)
6. **You disabled public access on Foundry and created a Private Endpoint, but your VNet container still gets `403 PublicNetworkAccessIsDisabled`. Why?**
   - A) Missing or misconfigured Private DNS Zone, so the container still resolves the public IP
   - B) `temperature` is too high
   - C) Python 3.14 is incompatible
   - D) `max_tokens` is too low
7. **Why is `Cognitive Services OpenAI User` preferred over `Contributor` for a production Python app?**
   - A) Least privilege: it grants inference only without allowing model deletion or key viewing
   - B) `Contributor` cannot call APIs
   - C) `Cognitive Services OpenAI User` is free
   - D) `Contributor` expires hourly
8. **An HR and an Engineering team share one Azure AI Search index. How do you prevent Engineers from seeing HR salary docs in RAG answers?**
   - A) Index Entra group/user ACLs on each chunk and enforce OData security filters at query time
   - B) Tell the LLM in the system prompt not to mention salaries
   - C) Increase `top_p`
   - D) Use a smaller embedding model
9. **When should you use a User-Assigned Managed Identity?**
   - A) When 10 microservices need identical permissions or you must assign RBAC before provisioning the compute
   - B) When you want to store API keys in Git
   - C) Only on Windows laptops
   - D) Never
10. **What happens if your app's Managed Identity has `Reader` on Foundry instead of `Azure AI User` / `Cognitive Services OpenAI User`?**
    - A) Inference calls fail with `403` because `Reader` is control-plane metadata only
    - B) Inference works normally
    - C) It automatically upgrades to `Owner`
    - D) It bypasses Private Endpoints

### Advanced Scenario-Based (5)
11. **A security audit flags that developers still use primary/secondary API keys against your production Foundry resource, even though the web app uses Managed Identity. What is the single most effective fix?**
    - A) Set `disableLocalAuth = true` on the Foundry resource (and enforce via Azure Policy)
    - B) Rotate the API keys weekly
    - C) Hide the keys in `.env`
    - D) Increase `temperature`
12. **An Azure AI Search Indexer needs to read PDFs from an Azure Storage account that has Public Network Access disabled. What must you configure?**
    - A) Enable Search's Managed Identity with `Storage Blob Data Reader` and configure a Shared Private Link / Trusted Services connection from Search to Storage
    - B) Make the Blob container anonymous public
    - C) Copy PDFs to GitHub
    - D) Disable RBAC on Storage
13. **You deploy an AI agent that can call an internal Finance API. How do you ensure the agent cannot access HR endpoints on the same backend?**
    - A) Scope the agent's identity/API token to least-privilege Finance-only RBAC/OAuth scopes and expose only Finance operations in its tool schema
    - B) Rely on the agent's system prompt
    - C) Grant `Owner` to the agent
    - D) Disable Private Endpoints
14. **A company wants zero secrets in its container environment variables and zero public endpoints for Foundry, Search, and Key Vault. Which combination meets this?**
    - A) Managed Identity (`DefaultAzureCredential`) + Least-Privilege RBAC + `disableLocalAuth` + Private Endpoints with Private DNS Zones
    - B) API keys in Key Vault accessed via Service Principal client secret in `.env`
    - C) Public endpoints with IP allowlisting only
    - D) `Owner` role on subscription
15. **Your RAG app authenticates users with Entra ID, and queries Azure AI Search on their behalf. Why is passing the user's group claims to a Search filter safer than letting the LLM filter results?**
    - A) Filtering at the Search engine layer prevents unauthorized chunks from ever entering the LLM context window (preventing prompt injection / leakage)
    - B) LLMs cannot read JSON
    - C) Search filters reduce token count to 0
    - D) It disables RBAC

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **A** — Managed Identity + Entra ID is completely keyless.
2. **A** — `disableLocalAuth = true` blocks all API key usage.
3. **A** — `Search Index Data Reader` provides least-privilege query access.
4. **A** — System-assigned = 1:1 lifecycle; User-assigned = standalone/reusable.
5. **A** — Private Endpoints map PaaS services to VNet private IPs.
6. **A** — Without Private DNS, FQDNs resolve to public IPs and hit the disabled public firewall.
7. **A** — Least privilege limits blast radius to data-plane inference only.
8. **A** — Index-level security filters enforce access control before retrieval.
9. **A** — User-assigned MIs are ideal for shared permissions and pre-provisioning RBAC.
10. **A** — `Reader` does not grant data-plane inference.
11. **A** — `disableLocalAuth = true` completely disables API keys.
12. **A** — Shared Private Link + Managed Identity (`Storage Blob Data Reader`) allows private indexing.
13. **A** — Enforce scope at the identity/API boundary, not just in prompts.
14. **A** — Full zero-trust: MI + RBAC + `disableLocalAuth` + Private Endpoints + Private DNS.
15. **A** — Pre-retrieval filtering keeps unauthorized data out of the LLM context entirely.

</details>

---

## 18. Official Microsoft References

- [Configure Private Links for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/configure-private-link)
- [Azure RBAC for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/rbac-azure-ai-foundry)

---

## 19. Revision Summary

- **Keyless:** `DefaultAzureCredential` + Managed Identity + `disableLocalAuth = true`.
- **Least Privilege:** Data-plane roles (`Cognitive Services OpenAI User`, `Search Index Data Reader`), never `Owner`.
- **Network:** Private Endpoints + Private DNS Zones + Disable Public Access.
- **RAG Security:** Security-trim at the **Azure AI Search** query layer, never via prompts alone.
