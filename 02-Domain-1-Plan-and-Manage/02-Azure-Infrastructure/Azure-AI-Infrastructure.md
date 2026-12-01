# Azure Infrastructure & Foundry Project Setup (Objectives D1.2.01, D1.2.02, D1.2.06)

**Domain:** 1 — Plan and manage an Azure AI solution (25–30%)  
**Subdomain:** 1.2 Set up AI solutions in Foundry  
**Objectives Covered:** `D1.2.01`, `D1.2.02`, `D1.2.06`  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Setting up an AI solution in **Microsoft Foundry** requires more than clicking "Create." You must design the surrounding Azure infrastructure—choosing between a **Foundry Resource + Project** architecture, planning **VNet integration**, configuring **connections** to storage and search, and provisioning **compute/storage** for stateful agent workloads.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Design Azure infrastructure for generative AI applications (`D1.2.01`).
- Design infrastructure for stateful, tool-using agent-based applications (`D1.2.02`).
- Configure **Microsoft Foundry projects**, connections, and RBAC (`D1.2.06`).

---

## 3. Prerequisites

- [Azure & Cloud Foundations](file:///d:/research/AI-103/01-Foundations/Azure-Fundamentals/Azure-Foundations.md) (`FND.05`)
- [Foundry Service Selection](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/01-Foundry-Service-Selection/Foundry-Service-Selection.md) (`D1.1`)

---

## 4. Detailed Conceptual Explanation

### Microsoft Foundry Hierarchy
- **Microsoft Foundry Resource:** The top-level Azure resource (provides shared security, networking, managed identity, and model endpoints).
- **Foundry Project:** A workspace/isolation boundary under the Foundry resource where a team manages its own **deployments**, **connections** (Azure AI Search, Blob Storage, Key Vault), **agents**, **datasets**, and **evaluations**.
- **Project Endpoint:** `https://<account>.services.ai.azure.com/api/projects/<project-name>` — the single endpoint used by `AIProjectClient`.

### Infrastructure for AI Apps vs. Agentic Apps (`D1.2.01` vs. `D1.2.02`)
- **Standard GenAI / RAG App:** Needs Foundry Resource + Project, Azure AI Search, Blob Storage (source docs), App Service / Container Apps (backend API), and Azure Monitor.
- **Agent-Based App:** Adds **stateful thread/memory storage** (managed by Foundry Agent Service or BYO Cosmos DB/Storage), **tool execution compute** (Azure Functions / Container Apps / MCP servers), **VNet injection / Private Endpoints** for internal APIs, and **Application Insights** for distributed agent tracing.

---

## 5. Technical Internals: Foundry Project & Connections

```mermaid
flowchart TD
  RG["Azure Resource Group"] --> FR["Microsoft Foundry Resource<br/>(Managed Identity + Networking)"]
  FR --> P1["Foundry Project A<br/>(Dev Team)"]
  FR --> P2["Foundry Project B<br/>(Prod Team)"]
  P1 --> Conn1["Connection: Azure AI Search"]
  P1 --> Conn2["Connection: Azure Storage"]
  P1 --> Conn3["Connection: Application Insights"]
  P1 --> Dep["Model & Agent Deployments"]
```

---

## 6. Architecture Diagram: Agentic Application Infrastructure (`D1.2.02`)

```mermaid
flowchart LR
  Client["Web / Teams Client"] --> APIM["Azure API Management<br/>(Rate Limiting & Auth)"]
  APIM --> ACA["Azure Container Apps<br/>(Agent Host / FastAPI)"]
  ACA -->|Entra MI| Foundry["Microsoft Foundry Project<br/>(Agent Service + LLMs)"]
  Foundry --> Search["Azure AI Search<br/>(Knowledge)"]
  Foundry --> Func["Azure Functions / MCP<br/>(Action Tools)"]
  Foundry --> AppIns["Application Insights<br/>(Traces & Tokens)"]
```

---

## 7. Azure Services Involved

- **Microsoft Foundry** (Resource & Project)
- **Azure Container Apps / App Service** (Application hosting)
- **Azure API Management (APIM)** (Enterprise AI gateway, token rate-limiting, multi-region load balancing)
- **Azure AI Search & Azure Storage** (Knowledge & document ingestion)
- **Azure Cosmos DB** (Optional BYO agent thread/memory persistence)

---

## 8. Real-World Examples

- **Multi-Team Enterprise:** One central Foundry Resource governed by Platform Security (Private Link + Entra ID), with separate **Foundry Projects** for HR, Finance, and Support so each team has isolated connections and evaluations.

---

## 9. Python Implementation

Connecting to a configured Foundry Project using `AIProjectClient` and inspecting project connections (see also [Lab 01](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/README.md)):

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

def inspect_project() -> None:
    endpoint = os.environ["PROJECT_ENDPOINT"]
    client = AIProjectClient(endpoint=endpoint, credential=DefaultAzureCredential())
    for conn in client.connections.list():
        print(f"Connection: {conn.name} | Type: {conn.type}")
```

---

## 10. Azure Portal Implementation

1. In Azure Portal or `ai.azure.com`, click **Create** → **Microsoft Foundry**.
2. Select **Subscription**, **Resource Group**, and **Region** (verify model availability!).
3. Enable **System-assigned Managed Identity**.
4. Create a **Project** and add **Connected resources** (Azure AI Search, Storage, Application Insights).

---

## 11. SDK/API Examples

Infrastructure-as-Code (Bicep / Azure CLI) creates repeatable environments:
```bash
az group create --name rg-ai103-dev --location eastus2
```

---

## 12. Security and Cost Considerations

- **Regional Co-location:** Place Foundry, Azure AI Search, and Storage in the **same region** to avoid cross-region egress charges and reduce RAG latency.
- **API Management as AI Gateway:** Use APIM in front of multiple Foundry endpoints to enforce per-consumer token quotas and circuit-breaking.

---

## 13. Comparison with Related Technologies

| Component | Purpose |
|---|---|
| **Foundry Resource** | Top-level Azure ARM resource (billing, networking, identity) |
| **Foundry Project** | Team workspace for connections, deployments, agents, and evals |
| **API Management** | Optional enterprise AI gateway for routing, caching, and token limits |

---

## 14. Common Mistakes

- Deploying Storage and AI Search in `westus` while Foundry is in `eastus2`, adding latency and data-egress fees.
- Giving developers `Owner` on the entire subscription instead of `Azure AI Developer` scoped to a specific Foundry Project.

---

## 15. Troubleshooting

- **Project cannot read Azure AI Search:** Verify the Foundry Project's Managed Identity has `Search Index Data Reader` on the Search service.
- **Connection not visible in code:** Ensure you are targeting the exact `PROJECT_ENDPOINT` URL (not just the top-level cognitive services endpoint).

---

## 16. Examination Preparation

- *"Isolate team workspaces while sharing governance"* → Multiple **Foundry Projects** under a **Foundry Resource**.
- *"Load balance across regions + enforce per-client token limits"* → **Azure API Management** as AI Gateway.
- *"Agentic infra vs. simple app"* → Agents need stateful thread/memory storage, tool compute, and distributed tracing.

---

## 17. Practice Questions

### Beginner (5)
1. **What is the primary purpose of a Microsoft Foundry Project?**
   - A) Replace Azure Subscriptions
   - B) Organize a team's model deployments, connections, agents, and evaluations in one workspace
   - C) Host Windows VMs
   - D) Store DNS records
2. **Which URL format does `AIProjectClient` expect?**
   - A) `https://<account>.services.ai.azure.com/api/projects/<project-name>`
   - B) `http://localhost:80`
   - C) `ftp://foundry.azure.com`
   - D) An Azure SQL connection string
3. **Why should Azure AI Search and Microsoft Foundry be deployed in the same region when possible?**
   - A) To minimize latency and avoid cross-region data transfer costs
   - B) Because Python requires it
   - C) To disable RBAC
   - D) To double token limits
4. **Which Azure service acts as an enterprise AI Gateway for rate-limiting and multi-region failover?**
   - A) Azure API Management (APIM)
   - B) Azure Key Vault
   - C) Azure Bastion
   - D) Azure Backup
5. **What does a Foundry Project Connection store?**
   - A) References and auth configuration to linked services like Azure AI Search, Storage, and App Insights
   - B) User passwords in plaintext
   - C) Model weights
   - D) Python source files

### Intermediate (5)
6. **What additional infrastructure does an agent-based application typically require compared to a single-turn RAG app?**
   - A) Stateful conversation/memory persistence, tool execution endpoints (Functions/APIs), and distributed tracing
   - B) Only a larger `temperature`
   - C) Disabling Managed Identity
   - D) Removing Azure Monitor
7. **Three product teams need separate connections and evaluations, but Security wants centralized Private Link and Entra governance. How should you structure Foundry?**
   - A) One Foundry Resource with centralized networking/governance and three separate Foundry Projects
   - B) Three separate Azure Subscriptions with public access
   - C) One shared project with no RBAC
   - D) Hardcoded API keys per team
8. **Your Foundry Agent needs to query an Azure AI Search index using keyless auth. Which RBAC role does the Foundry Managed Identity need on the Search service?**
   - A) `Search Index Data Reader` (and `Search Service Contributor` if managing indexes)
   - B) `Billing Reader`
   - C) `Network Contributor`
   - D) `SQL DB Contributor`
9. **Which Azure hosting service is best suited for running a containerized Python agent API that scales to zero when idle?**
   - A) Azure Container Apps
   - B) Bare-metal Dedicated Host
   - C) Azure DNS
   - D) Azure Files
10. **Why attach Application Insights to a Foundry Project during setup?**
    - A) To capture distributed traces, token usage, latency, and agent step telemetry
    - B) To store PDFs
    - C) To replace Entra ID
    - D) To fine-tune models

### Advanced Scenario-Based (5)
11. **An enterprise deploys Foundry in `eastus2`, `swedencentral`, and `uksouth` to avoid regional capacity bottlenecks, and needs a single endpoint with automatic `429` failover and per-department token quotas. What should you place in front of Foundry?**
    - A) Azure API Management (APIM) with GenAI gateway policies (circuit breaker, load balancing, token-limit policy)
    - B) Azure Blob Storage
    - C) A Python `while True` loop on the client
    - D) Azure Key Vault
12. **An agent must execute internal HR payroll queries on an on-premises/VNet-isolated REST API. How do you design the network infrastructure?**
    - A) Integrate the agent host and Foundry/Functions with the VNet using Private Endpoints / VNet integration and ExpressRoute/VPN
    - B) Expose the HR payroll API to the public internet
    - C) Paste payroll CSVs into the system prompt
    - D) Disable HTTPS
13. **You are provisioning Foundry infrastructure for Dev, Staging, and Prod. How should you manage configuration differences across environments?**
    - A) Parameterized Bicep/Terraform IaC templates + environment-specific Foundry Projects + CI/CD pipelines
    - B) Manual clicking in the Azure Portal for Prod only
    - C) Copy-pasting `.env` files into Docker images
    - D) Sharing one Prod project for Dev testing
14. **A Foundry Project connection to Azure Storage fails with `AuthorizationFailure`. Public network access on Storage is disabled. What are the two most likely causes?**
    - A) Missing `Storage Blob Data Reader` RBAC role on the Foundry Managed Identity, or Storage firewall/Private Endpoint blocking Foundry access
    - B) `temperature` is too high
    - C) Python 3.14 is installed
    - D) Wrong `max_tokens`
15. **Your agent application handles long-running multi-step research tasks (2–5 minutes). Which compute pattern avoids HTTP request timeouts?**
    - A) Asynchronous background execution (e.g., Azure Container Apps Jobs / Durable Functions / Queue-triggered worker + status polling or WebSockets)
    - B) Synchronous 300-second blocking HTTP call from the browser
    - C) Lowering `top_p`
    - D) Increasing `max_tokens`

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **B** — Foundry Projects isolate a team's deployments, connections, agents, and evals.
2. **A** — `AIProjectClient` uses the project endpoint URL.
3. **A** — Co-location minimizes latency and cross-region egress fees.
4. **A** — APIM provides AI gateway capabilities (rate limits, failover, routing).
5. **A** — Connections link external Azure services cleanly to the project.
6. **A** — Agents require persistent state, tool compute, and tracing.
7. **A** — One Foundry Resource + multiple Projects balances governance and team isolation.
8. **A** — `Search Index Data Reader` grants data-plane query access.
9. **A** — Azure Container Apps supports serverless/scale-to-zero containers.
10. **A** — App Insights powers OpenTelemetry tracing and token/latency telemetry.
11. **A** — APIM GenAI policies handle `429` failover and token-rate limiting.
12. **A** — VNet integration + Private Endpoints keep internal APIs off the public internet.
13. **A** — IaC + isolated environment projects prevent configuration drift.
14. **A** — Both RBAC (`Storage Blob Data Reader`) and Private Endpoint/trusted service firewall rules are required.
15. **A** — Async background workers avoid HTTP gateway timeouts.

</details>

---

## 18. Official Microsoft References

- [Create and Manage Microsoft Foundry Projects](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/create-projects)
- [Azure API Management GenAI Gateway Capabilities](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities)

---

## 19. Revision Summary

- **Foundry Resource** (governance/network) → **Foundry Projects** (team workspaces).
- **Co-locate** Foundry, AI Search, and Storage in the same region.
- Use **APIM** for multi-region failover and token rate-limiting; use **async workers** for long-running agents.
