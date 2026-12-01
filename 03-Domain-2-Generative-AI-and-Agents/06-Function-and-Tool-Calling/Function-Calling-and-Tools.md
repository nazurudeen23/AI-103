# Function Calling, Tool Schemas, & Integrations (Objectives D2.2.06, D2.2.07, D2.2.11 – D2.2.15)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomain:** 2.2 Build agents using Foundry  
**Objectives Covered:** `D2.2.06`, `D2.2.07`, `D2.2.11`–`D2.2.15` (7 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Tools transform an LLM from a text generator into an actionable system. You must know how to design **JSON tool schemas**, implement the **function-calling loop**, and integrate **external APIs (OpenAPI / MCP)**, **Azure AI Search**, **Azure Content Understanding**, and **custom Python functions** with Foundry agents.

## 2. Learning Objectives
- Define clean, unambiguous **tool schemas** and **design agent tools** (`D2.2.06`, `D2.2.15`).
- Implement **function calling** and **custom function integration** (`D2.2.07`, `D2.2.14`).
- Integrate **external APIs**, **Azure AI Search**, and **Azure Content Understanding** with agents (`D2.2.11`–`D2.2.13`).

## 3. Prerequisites
- [Foundry Agents & Memory](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/05-Agents/Foundry-Agents-and-Memory.md)

## 4. Detailed Conceptual Explanation
- **Tool Schemas (`D2.2.06`):** JSON Schema with `name`, clear `description` (tells the model *when* to use it), `parameters` (`type`, `enum`, `description`, `required`), and `strict: true` when supported.
- **Function Calling (`D2.2.07`):** The LLM does **not** execute your Python function directly; it outputs a structured `tool_calls` request (`name` + JSON `arguments`). Your app (or Foundry Agent Service for managed tools) executes it and feeds the result back as a `tool` message.
- **Enterprise Integrations (`D2.2.11`–`D2.2.13`):**
  - *APIs:* OpenAPI 3.0 spec tools or Model Context Protocol (MCP) servers.
  - *Search:* Azure AI Search tool for grounded retrieval.
  - *Content Understanding:* Custom tool/analyzer invocation so an agent can extract structured JSON from an uploaded PDF/image/video on demand.

## 5. Technical Internals
```mermaid
sequenceDiagram
  participant App as Python Orchestrator
  participant LLM as Foundry LLM
  participant Fn as Custom Python / API / CU Tool
  App->>LLM: User Goal + Tool Schemas
  LLM-->>App: finish_reason="tool_calls" (name, args JSON)
  App->>App: Validate args & check RBAC/HITL
  App->>Fn: Execute tool safely
  Fn-->>App: JSON Result (or structured error)
  App->>LLM: Append tool result message
  LLM-->>App: Final natural-language answer
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry Agent Service** (OpenAPI, MCP, Search, Code Interpreter, Function tools)
- **Azure Content Understanding** & **Azure AI Search** & **Azure Functions**

## 8. Real-World Examples
- A claims agent calls `analyze_damage_photo` (Content Understanding), `lookup_policy` (AI Search), and `create_claim_ticket` (OpenAPI REST tool).

## 9. Python Implementation
See [Lab 05: Function Calling](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-05-Function-Calling/README.md) for a complete executable multi-tool function-calling loop with schema validation and error recovery.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Agents** → **Actions → + Add**: select **OpenAPI 3.0 specified tool**, **Azure Function**, or **MCP**, and paste the spec/endpoint.

## 11. SDK/API Examples
Pass `tools=[{"type": "function", "function": {...}}]` to `.chat.completions.create(...)` or configure `FunctionTool` / `OpenApiTool` / `AzureAISearchTool` on `project_client.agents`.

## 12. Security and Cost Considerations
- Validate all LLM-generated tool arguments on the server (never pass raw LLM strings to `eval()` or unparameterized SQL!).
- Keep tool count focused (ideally < 15–20 tools per agent) to avoid schema token bloat and tool confusion.

## 13. Comparison with Related Technologies
| Tool Type | Executed By | Best For |
|---|---|---|
| **Custom Python Function** | Your app process | Local/internal business logic |
| **OpenAPI / MCP Tool** | Foundry / Remote Server | Standardized REST APIs & reusable tool servers |
| **Built-in Search / Code Interpreter** | Foundry Managed Runtime | Enterprise RAG & sandboxed Python math/charts |

## 14. Common Mistakes
- Vague tool descriptions causing the model to pick the wrong tool or hallucinate arguments.
- Letting unhandled Python exceptions crash the agent loop instead of returning `{"error": "..."}` to the model.

## 15. Troubleshooting
- **Model passes wrong date/ID format:** Add `enum` constraints, regex/format hints in parameter `description`, and `strict: true` schema mode.

## 16. Examination Preparation
- Know that **the model emits a tool call JSON; the app/runtime executes it**.
- *"Connect agent to existing REST microservice without writing glue code"* → **OpenAPI tool** (or **MCP**).

## 17. Practice Questions
### Beginner (5)
1. Does the LLM execute your local Python function directly? A) No—it emits tool call JSON and your app/runtime executes it B) Yes, inside GPU memory C) Only in Prod D) Only with `temperature=1`
2. What helps an LLM choose the right tool? A) Clear tool `name`, `description`, and typed parameter schemas B) High `temperature` C) Removing `required` fields D) Disabling logging
3. Which standard lets you attach an existing REST API declaratively to a Foundry agent? A) OpenAPI 3.0 specification B) PNG C) WAV D) CSV
4. What should a tool return if a downstream API times out? A) A structured JSON error message so the agent can recover or inform the user B) Raw stack trace with API keys C) `sys.exit(1)` D) Empty string
5. Which tool gives an agent access to multimodal document/video extraction? A) Azure Content Understanding integration B) `time.sleep` C) `math.sqrt` D) Azure DNS
### Intermediate (5)
6. Why use `enum` in a tool schema parameter (e.g., `status: ["open", "closed"]`)? A) Constrains the model to valid values and prevents argument hallucinations B) Increases cost C) Disables RBAC D) Speeds up `pip`
7. An agent has 60 overlapping tools and frequently picks the wrong one. What is the best fix? A) Consolidate/prune tools, sharpen descriptions, or split into specialized sub-agents B) Set `temperature=2.0` C) Remove `required` D) Disable Search
8. Why must you use parameterized SQL queries inside a `query_database` tool? A) Prevent SQL injection from prompt-injected user inputs B) Improve `top_p` C) Reduce embedding dimensions D) Enable TTS
9. What is `strict: true` in function tool schemas? A) Enforces guaranteed schema adherence for generated tool arguments B) Disables content filters C) Enables PTU D) Blocks all tools
10. When is Model Context Protocol (MCP) useful? A) Standardized way to expose external tools/data servers across agents and clients B) Replacing Entra ID C) Compressing PDFs D) Generating video
### Advanced Scenario-Based (5)
11. An agent calls `get_invoice(invoice_id)` with `"INV-123"` when the API expects integer `123`. How do you fix this reliably? A) Define `invoice_id` as `type: "integer"` in the JSON Schema with description `"Numeric ID without INV- prefix"` + `strict: true` B) Raise `temperature` C) Remove schema D) Switch to SLM
12. A user asks an agent to "summarize the attached 20-page scanned PDF contract and check if it violates our policy." Which two tool integrations work together? A) Azure Content Understanding (extract clean Markdown/fields from PDF) + Azure AI Search (retrieve company policy) B) Image generation + Translator C) TTS + Key Vault D) `CodeInterpreter` only
13. Your app executes tool calls sequentially even when the LLM emits 3 independent `get_weather` calls in one turn. How do you cut latency 3×? A) Execute the parallel `tool_calls` concurrently using `asyncio.gather()` and append all 3 `tool` messages before the next LLM call B) Call the LLM 3 times C) Increase `max_tokens` D) Set `temperature=0`
14. A custom function tool modifies customer billing records. How do you secure it? A) Validate arguments server-side, scope the tool's Entra token to least-privilege, and require HITL approval before committing B) Trust the LLM's JSON blindly C) Grant `Owner` D) Disable audit logs
15. An agent repeatedly calls a failing API in a loop. What two safeguards stop this? A) Cap `max_tool_calls` per run + return a clear non-retryable error message in the tool response B) Remove `try/except` C) Increase `top_p` D) Disable timeouts

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Function Calling & Tools in Microsoft Foundry Agents](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/how-to/tools/function-calling)

## 19. Revision Summary
- **Schema Design:** Clear descriptions + `enum` + `required` + `strict: true`.
- **Execution:** Model emits JSON; app/runtime validates, checks RBAC/HITL, executes (concurrently when parallel), and returns structured results/errors.
