# Models, Deployments, & Foundry SDKs (Objectives D2.1.01 – D2.1.05, D2.1.18 – D2.1.21)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomain:** 2.1 Build generative applications using Foundry  
**Objectives Covered:** `D2.1.01`–`D2.1.05`, `D2.1.18`–`D2.1.21` (9 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Building generative AI apps on Azure starts with deploying models in **Microsoft Foundry** and consuming them via **Foundry SDKs (`azure-ai-projects`, `openai`)** and **Foundry connectors**. You must know how to deploy LLMs, SLMs, code-generation models, and multimodal models, connect Python apps to Foundry projects using keyless `DefaultAzureCredential`, and integrate generative workflows cleanly.

## 2. Learning Objectives
- Deploy and consume **LLMs**, **SLMs**, **code-generation models**, and **multimodal models** (`D2.1.01`–`D2.1.05`).
- Use **Foundry SDKs** (`AIProjectClient`, `.get_openai_client()`) and **connectors** (`D2.1.18`, `D2.1.19`).
- Connect applications to **Foundry projects** and integrate generative workflows (`D2.1.20`, `D2.1.21`).

## 3. Prerequisites
- [Foundry Service Selection](file:///d:/research/AI-103/02-Domain-1-Plan-and-Manage/01-Foundry-Service-Selection/Foundry-Service-Selection.md)
- [Lab 01: Python & Azure Setup](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/README.md)

## 4. Detailed Conceptual Explanation
- **Deploying & Consuming Models (`D2.1.01`–`D2.1.05`):**
  - *LLMs (GPT-4o, GPT-4.1, o-series):* General reasoning, chat, and structured generation.
  - *SLMs (Phi-4, mini models):* Fast, low-cost classification, summarization, and edge/high-volume tasks.
  - *Code-Generation Models:* Specialized for synthesizing, refactoring, and explaining code (e.g., GPT-4.1 / Codex-class).
  - *Multimodal Models:* Accept text + image/audio inputs in `messages` (`content` array with `text` and `image_url`).
- **Foundry SDKs & Connectors (`D2.1.18`, `D2.1.19`):**
  - `AIProjectClient` (`azure-ai-projects`) connects via `PROJECT_ENDPOINT` + `DefaultAzureCredential()`.
  - `project_client.get_openai_client()` returns a pre-authenticated OpenAI client wired to your Foundry project's deployments (supporting `responses.create` and `chat.completions.create`).
  - **Connectors** (`project_client.connections`) store managed references to Azure AI Search, Blob Storage, Key Vault, and external data sources so your app code doesn't hardcode downstream credentials.

## 5. Technical Internals
```mermaid
sequenceDiagram
  participant App as Python Application
  participant Cred as DefaultAzureCredential
  participant Proj as AIProjectClient (Foundry Project)
  participant OAI as .get_openai_client()
  App->>Cred: Request Entra ID Token
  App->>Proj: Connect(endpoint=PROJECT_ENDPOINT, credential=Cred)
  Proj->>OAI: Retrieve authenticated OpenAI client
  App->>OAI: responses.create / chat.completions.create(model="gpt-4o-mini", ...)
  OAI-->>App: Generated response + usage tokens
```

## 6. Architecture Diagram
```mermaid
flowchart LR
  App["FastAPI / Python App"] --> SDK["azure-ai-projects<br/>AIProjectClient"]
  SDK --> Conn["Foundry Connections<br/>(Search, Storage, KV)"]
  SDK --> Models["Model Deployments<br/>(LLM, SLM, Code, Multimodal)"]
```

## 7. Azure Services Involved
- **Microsoft Foundry** (Model Catalog, Deployments, Connections, Project Endpoint)
- **Microsoft Entra ID** (`DefaultAzureCredential`)

## 8. Real-World Examples
- A developer portal uses a **code-generation model** for PR reviews, an **SLM** to auto-label GitHub issues, and a **multimodal model** to inspect UI bug screenshots—all invoked through one `AIProjectClient`.

## 9. Python Implementation
See [Lab 03: Generative AI Application](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-03-Generative-AI-Application/README.md) for the complete executable project. Core SDK pattern:
```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai_client = project.get_openai_client()
response = openai_client.chat.completions.create(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    messages=[{"role": "user", "content": "Summarize Azure RBAC in 1 sentence."}],
    temperature=0.2,
)
print(response.choices[0].message.content)
```

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Models + endpoints** → **+ Deploy model** → choose base model, deployment name, and TPM capacity; copy the **Project endpoint** from Project Overview.

## 11. SDK/API Examples
`pip install azure-ai-projects azure-identity openai`. Both `chat.completions.create()` and the newer `responses.create()` are supported via `project.get_openai_client()`.

## 12. Security and Cost Considerations
Use `DefaultAzureCredential` (keyless), pin model versions in production, and match model size (SLM vs. LLM) to task complexity.

## 13. Comparison with Related Technologies
| SDK Approach | Purpose |
|---|---|
| **`AIProjectClient` (`azure-ai-projects`)** | Unified Foundry project entry point (deployments, agents, connections, OpenAI client) |
| **Raw `AzureOpenAI` client** | Direct model inference only; lacks Foundry project connections, agents, and evaluations |

## 14. Common Mistakes
- Passing the raw Cognitive Services endpoint instead of the Foundry **Project** endpoint (`/api/projects/<name>`) to `AIProjectClient`.
- Mixing up the *model name* with the *deployment name* when calling `.create(model=...)`.

## 15. Troubleshooting
- **`404 DeploymentNotFound`:** Pass your custom **deployment name** (not base model ID) to `model=...`.
- **`401/403`:** Verify `Azure AI User` / `Cognitive Services OpenAI User` RBAC role.

## 16. Examination Preparation
- Know that `AIProjectClient.get_openai_client()` bridges Foundry projects with standard OpenAI Python calls.
- Know when to use SLMs vs. LLMs vs. Multimodal models.

## 17. Practice Questions
### Beginner (5)
1. **Which method on `AIProjectClient` returns an authenticated OpenAI client?** A) `get_blob_client()` B) `get_openai_client()` C) `get_sql_client()` D) `get_key_vault()`
2. **What value do you pass to the `model` parameter when calling a Foundry deployment?** A) Subscription ID B) Your deployment name C) Resource Group name D) Python version
3. **Which model class is best for low-cost, high-volume ticket classification?** A) SLM B) Video generation model C) Custom Speech D) Large reasoning LLM
4. **What do Foundry Project Connections manage?** A) Linked services like Azure AI Search and Storage B) Local Python `.venv` C) DNS TTLs D) Git branches
5. **Which credential class enables keyless auth in `AIProjectClient`?** A) `DefaultAzureCredential` B) `PlaintextPassword` C) `BasicAuth` D) `StaticKey`
### Intermediate (5)
6. **Why prefer `AIProjectClient` over standalone `AzureOpenAI` in a Foundry project?** A) Unified access to deployments, connections, agents, datasets, and OpenAI client B) Free tokens C) Disables RBAC D) Only works offline
7. **You pass an image URL and a question to a model. Which model capability is required?** A) Multimodal model B) Embedding model C) Text-only SLM D) Translator
8. **Your call fails with `DeploymentNotFound` even though `gpt-4o` exists in the catalog. Why?** A) You didn't deploy it or passed the catalog name instead of your deployment name B) Python 3.14 error C) `temperature=0` D) Missing `max_tokens`
9. **Which deployment option suits generating unit tests and refactoring Python code?** A) Code-generation / coding-capable LLM B) Speech-to-Text C) Image inpainting D) Document OCR
10. **Where does `AIProjectClient` get the Foundry project URL in production?** A) Environment variable (`PROJECT_ENDPOINT`) B) Hardcoded in Git C) Browser cookies D) SQL table
### Advanced Scenario-Based (5)
11. **An app needs to call a deployed LLM, read an Azure AI Search connection, and invoke a Foundry Agent using one identity. Which SDK pattern fits?** A) Instantiate `AIProjectClient(endpoint, DefaultAzureCredential())` and use `.get_openai_client()`, `.connections`, and `.agents` B) Create 3 separate API keys in code C) Use `curl` subprocesses D) Disable Entra ID
12. **A team builds a PR assistant that summarizes diffs (10k lines) and flags security bugs. They currently use a 3B SLM and miss subtle logic flaws. What should they change?** A) Upgrade the code-review step to a frontier reasoning/code LLM while keeping the SLM for simple PR labeling B) Increase `temperature` to 1.8 C) Remove system prompt D) Switch to TTS
13. **Your app works locally with `az login` but fails in Azure Container Apps with `DefaultAzureCredential failed`. What is missing?** A) Enable Managed Identity on Container Apps and assign `Azure AI User` / `Cognitive Services OpenAI User` RBAC on the Foundry resource B) Copy `.azure` folder into Docker C) Hardcode API key D) Disable HTTPS
14. **You need to pass both a UI screenshot and error logs to diagnose a crash in one inference call. How do you structure the request?** A) Multimodal `messages` payload containing both `text` and `image_url` content parts to a multimodal model B) Run OCR only C) Convert screenshot to CSV D) Use Translator
15. **A developer accidentally hardcodes `endpoint` and `api_key` in `app.py`. How do you remediate for AI-103 best practices?** A) Move `PROJECT_ENDPOINT` to env vars, switch to `DefaultAzureCredential()`, set `disableLocalAuth=true`, and rotate/revoke the exposed key B) Rename `app.py` C) Set `temperature=0` D) Zip `.env`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. B | 2. B | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [`azure-ai-projects` Python SDK](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-projects-readme)

## 19. Revision Summary
- `AIProjectClient(endpoint, DefaultAzureCredential())` → `.get_openai_client()`, `.connections`, `.agents`.
- Always pass your **deployment name** to `model=...`.
