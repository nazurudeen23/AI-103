# Building Foundry Agents, State, & Memory (Objectives D2.2.01 – D2.2.05, D2.2.08 – D2.2.10, D2.2.21)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomain:** 2.2 Build agents using Foundry  
**Objectives Covered:** `D2.2.01`–`D2.2.05`, `D2.2.08`–`D2.2.10`, `D2.2.21` (9 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
**Microsoft Foundry Agent Service** provides a managed runtime for building, deploying, and scaling stateful AI agents. You define the agent's **role**, **goals**, **instructions**, **conversation tracking/state**, **memory**, and **knowledge/retrieval integration**, then deploy it via `AIProjectClient`.

## 2. Learning Objectives
- Design **agent architecture**, **roles**, and **goals** (`D2.2.01`–`D2.2.03`).
- Implement **conversation tracking**, **conversation state**, and **conversation memory** (`D2.2.04`, `D2.2.05`, `D2.2.09`).
- Integrate **retrieval & enterprise knowledge** into agents (`D2.2.08`, `D2.2.10`) and **deploy agents** (`D2.2.21`).

## 3. Prerequisites
- [Agent Engineering Fundamentals](file:///d:/research/AI-103/01-Foundations/Agent-Fundamentals/Agent-Fundamentals.md) (`FND.04`)

## 4. Detailed Conceptual Explanation
- **Agent Architecture (`D2.2.01`–`D2.2.03`):** Clear separation of **Role** (who the agent is), **Goal** (what success looks like), **Constraints** (what it must never do), and **Tools/Knowledge**.
- **Conversation Tracking & State (`D2.2.04`, `D2.2.05`):** Each user session maps to a persistent **Thread / Conversation ID**. Foundry manages message history and run state (`queued` → `in_progress` → `requires_action` → `completed`).
- **Memory (`D2.2.09`):**
  - *Short-term:* Active thread messages (windowed/summarized to fit context).
  - *Long-term:* External user profile / preference / past-case store (Cosmos DB / AI Search) retrieved at session start.
- **Knowledge & Retrieval Integration (`D2.2.08`, `D2.2.10`):** Attach Azure AI Search indexes, SharePoint, or file-search vector stores directly as agent knowledge tools so the agent decides *when* to query knowledge.
- **Deployment (`D2.2.21`):** Publish prompt agents via Foundry Agent Service or package custom-orchestrated agents as hosted containers.

## 5. Technical Internals
```mermaid
sequenceDiagram
  participant User
  participant App as Client App
  participant AgentSvc as Foundry Agent Service
  participant Search as Azure AI Search (Knowledge)
  User->>App: Start chat (session_id)
  App->>AgentSvc: Create/Reuse Thread + Add User Message
  App->>AgentSvc: Run Agent on Thread
  AgentSvc->>Search: Agent invokes Knowledge Tool
  Search-->>AgentSvc: Grounded Chunks
  AgentSvc-->>App: Completed Run + Assistant Message + Citations
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry Agent Service** (`project_client.agents`)
- **Azure AI Search** (Knowledge grounding)
- **Azure Cosmos DB** (Optional BYO thread/long-term memory persistence)

## 8. Real-World Examples
- **IT Onboarding Agent:** Tracks multi-day onboarding checklists across sessions (long-term memory) while answering company IT policies from Azure AI Search.

## 9. Python Implementation
See [Lab 06: AI Agent](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-06-AI-Agent/README.md) for the complete executable agent with conversation state, memory, and knowledge integration.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Agents** → **+ New agent**: set Name, Model deployment, Instructions, Knowledge (Azure AI Search), and Actions (tools), then test in Playground.

## 11. SDK/API Examples
Using `azure-ai-projects`: `project_client.agents.create_agent(...)`, `threads.create()`, `messages.create(...)`, `runs.create_and_process(...)`.

## 12. Security and Cost Considerations
- Summarize/truncate long conversation threads to avoid quadratic token growth.
- Isolate thread IDs per authenticated user (`user_id` check) so User A can never read User B's thread.

## 13. Comparison with Related Technologies
| Memory Type | Scope | Storage |
|---|---|---|
| **Thread / Conversation State** | Single session | Foundry Agent Thread / Cosmos DB |
| **Long-Term Memory** | Cross-session | Azure AI Search / Cosmos DB / SQL |

## 14. Common Mistakes
- Creating a brand-new thread on every message (loses conversation state!).
- Allowing any client to pass an arbitrary `thread_id` without verifying ownership.

## 15. Troubleshooting
- **Agent ignores knowledge base:** Ensure instructions explicitly tell the agent to consult its search/knowledge tool before answering policy questions.

## 16. Examination Preparation
- *"Maintain multi-turn state automatically"* → **Foundry Agent Threads / Conversations**.
- *"Remember user preferences across weeks"* → **Long-term persistent memory store**.

## 17. Practice Questions
### Beginner (5)
1. What tracks message history in a Foundry Agent session? A) Thread / Conversation B) Resource Group C) Private DNS D) `requirements.txt`
2. What happens if you create a new thread for every user turn? A) Conversation memory is lost B) Cost drops to $0 C) Speed doubles D) RBAC resets
3. Which service provides enterprise knowledge grounding to an agent? A) Azure AI Search B) Azure Bastion C) Azure DNS D) Key Vault
4. What defines an agent's boundaries and persona? A) Role and Instructions B) `max_tokens` C) `pip` D) VNet
5. Which run status indicates an agent is waiting for your app to execute a client-side function? A) `requires_action` B) `deleted` C) `404` D) `paused_billing`
### Intermediate (5)
6. How do you prevent User A from reading User B's agent conversation? A) Bind `thread_id` to authenticated `user_id` on the server and verify ownership on every request B) Rely on random UUIDs alone C) Disable Entra ID D) Share one global thread
7. Why summarize older turns in a 100-turn agent thread? A) Control input token cost and prevent context-window overflow B) Increase temperature C) Disable tools D) Skip RBAC
8. Difference between agent Retrieval integration and static RAG? A) An agent autonomously decides *if and when* to query retrieval tools (and can refine queries across steps) B) Agents cannot use Search C) Static RAG uses agents D) No difference
9. Where should cross-session user preferences be stored? A) Persistent external store (Cosmos DB / AI Search) retrieved by user ID B) In `temperature` C) In `.env` D) Nowhere
10. When deploying a custom Python agent framework (e.g., complex graph logic) rather than a declarative prompt agent, where do you host it? A) Hosted/Containerized Agent (Azure Container Apps / Foundry hosting) B) Static Blob website C) Key Vault D) Azure DNS
### Advanced Scenario-Based (5)
11. A customer-support agent remembers context within a chat, but forgets the customer's tier and past tickets next week. What is missing? A) Long-term memory integration (e.g., Cosmos DB / CRM lookup tool keyed by customer ID) B) Higher `temperature` C) Larger `max_tokens` D) Fine-tuning
12. Your agent answers policy questions from pretraining instead of calling its attached Azure AI Search tool. Which two fixes help? A) Update agent instructions to mandate searching the knowledge tool first, and verify the Search tool description clearly states what topics it covers B) Remove the Search tool C) Increase `top_p` D) Disable tracing
13. During peak load, an agent thread grows to 80k tokens and hits rate limits (`429`). What architectural change fixes this? A) Implement sliding-window + summary memory compression on the thread B) Double `max_tokens` C) Remove RBAC D) Switch to TTS
14. You need to deploy an agent update to Production without breaking active user threads. What should you test in Staging first? A) Prompt + tool schema compatibility and evaluation suite against golden multi-turn conversations B) Delete all Prod threads C) Auto-upgrade blindly D) Disable safety filters
15. An agent needs to answer questions from both internal SharePoint docs and live SQL order status. How should you design its knowledge/tool setup? A) Attach Azure AI Search/SharePoint as knowledge + an OpenAPI/Function tool for live SQL lookups B) Fine-tune on SQL nightly C) Paste SQL into system prompt D) Use Vision OCR

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Microsoft Foundry Agent Service Overview](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview)

## 19. Revision Summary
- **Thread/Conversation** = short-term state; **External DB/Search** = long-term memory.
- Always authorize `thread_id` ownership per user and compress long histories.
