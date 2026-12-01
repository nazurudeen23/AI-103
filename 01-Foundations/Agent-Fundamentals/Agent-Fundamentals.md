# Agent Engineering Fundamentals

**Module ID:** `FND.04` | **Scope:** Prerequisite Foundation (Supports Domains 1 & 2)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Microsoft AI-103 places heavy emphasis on **agentic solutions** (Domain 2 is 30–35% of the exam). Unlike a stateless chatbot that answers one prompt at a time, an **AI Agent** perceives goals, reasons across multiple steps, maintains **memory**, invokes **tools** (APIs, search, code), and coordinates with humans or other agents.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Distinguish **traditional software**, **stateless LLM apps**, and **agentic AI systems**.
- Explain the core components of an agent: **Instructions/Role**, **Model**, **Memory**, **Tools**, and **Orchestration/Planning**.
- Compare **single-agent** vs. **multi-agent** architectures.
- Explain **human-in-the-loop (HITL)** approval, **agent reliability**, and **agent security**.

---

## 3. Prerequisites

- [Generative AI Engineering Fundamentals](file:///d:/research/AI-103/01-Foundations/Generative-AI/Generative-AI-Engineering.md) (`FND.03`).

---

## 4. Detailed Conceptual Explanation

### Traditional Apps vs. Workflows vs. Agents
- **Traditional Automation:** Deterministic `if/else` code or fixed workflows (e.g., Logic Apps). Fast and predictable, but brittle on unstructured inputs.
- **Generative Workflow:** Fixed sequence of LLM calls (e.g., Summarize → Translate). Developer controls the control flow.
- **AI Agent:** The LLM itself participates in **control flow**—deciding *which* tool to call, *what* arguments to pass, whether to retry, and *when* the goal is complete.

### Core Agent Building Blocks
1. **Role & Instructions:** System prompt defining persona, boundaries, and goal.
2. **Planning & Reasoning Loop:** Observe → Think/Plan → Act (Tool Call) → Observe Tool Result → Repeat or Respond.
3. **Memory:** Short-term (conversation thread/state) and long-term (vector store / external DB).
4. **Tools:** Functions, OpenAPI endpoints, Azure AI Search, Code Interpreter, Content Understanding, MCP servers.
5. **Oversight & Guardrails:** Human approval gates for high-impact actions, tool-access controls, and max-iteration limits.

---

## 5. Technical Internals: The Agent Execution Loop

```mermaid
sequenceDiagram
  participant User
  participant Agent as Foundry Agent
  participant LLM as Reasoning Model
  participant Tool as External Tool / API
  User->>Agent: "Check order #1042 and issue refund if delayed"
  Agent->>LLM: System + History + Tool Schemas + User Goal
  LLM-->>Agent: Tool Call: get_order_status(order_id="1042")
  Agent->>Tool: Execute get_order_status("1042")
  Tool-->>Agent: {"status": "delayed_5_days", "amount": 49.00}
  Agent->>LLM: Append Tool Result
  LLM-->>Agent: Tool Call: request_refund_approval(order_id="1042", amount=49.00)
  Agent->>User: Human-in-the-Loop: Approve $49.00 refund?
```

---

## 6. Architecture Diagram: Single-Agent vs. Multi-Agent

```mermaid
flowchart LR
  subgraph Single["Single-Agent Architecture"]
    U1["User"] --> A1["Generalist Agent"]
    A1 --> T1["Search Tool"]
    A1 --> T2["SQL Tool"]
    A1 --> T3["Email Tool"]
  end
  subgraph Multi["Multi-Agent Orchestration"]
    U2["User"] --> Orch["Orchestrator / Router Agent"]
    Orch --> R["Research Agent"]
    Orch --> W["Writer Agent"]
    Orch --> Rev["Reviewer / Guardrail Agent"]
  end
```

---

## 7. Azure Services Involved

- **Microsoft Foundry Agent Service (`AIProjectClient.agents`):** Managed runtime for threads/conversations, tool execution, state, and enterprise security.
- **Microsoft Agent Framework:** Code-first Python/C# framework for custom single- and multi-agent orchestration.
- **Azure AI Search / Content Understanding / Functions / Logic Apps:** Common enterprise tools bound to agents.

---

## 8. Real-World Examples

- **Single Agent:** IT Helpdesk agent that searches the KB and resets passwords (with user confirmation).
- **Multi-Agent:** Triage agent → Policy Research agent → Compliance Reviewer agent → Final Response.

---

## 9. Python Implementation

Local-only Python demonstration of a **bounded tool-calling agent loop** with max-step safety and human-approval gating:

```python
from typing import Callable

def get_order_status(order_id: str) -> dict:
    return {"order_id": order_id, "status": "delayed", "eligible_for_refund": True}

TOOLS: dict[str, Callable[..., dict]] = {
    "get_order_status": get_order_status,
}

def run_bounded_agent_step(tool_name: str, args: dict, requires_approval: bool = False, approved: bool = False) -> dict:
    if tool_name not in TOOLS:
        raise ValueError(f"Blocked unknown tool: {tool_name}")
    if requires_approval and not approved:
        return {"status": "PENDING_HUMAN_APPROVAL", "tool": tool_name, "args": args}
    return {"status": "EXECUTED", "result": TOOLS[tool_name](**args)}

if __name__ == "__main__":
    print(run_bounded_agent_step("get_order_status", {"order_id": "1042"}))
    print(run_bounded_agent_step("get_order_status", {"order_id": "1042"}, requires_approval=True, approved=False))
```

**Expected Output:**
```text
{'status': 'EXECUTED', 'result': {'order_id': '1042', 'status': 'delayed', 'eligible_for_refund': True}}
{'status': 'PENDING_HUMAN_APPROVAL', 'tool': 'get_order_status', 'args': {'order_id': '1042'}}
```

---

## 10. Azure Portal Implementation

In **Microsoft Foundry**, open **Agents** to create a prompt agent, attach knowledge (Azure AI Search) and actions (OpenAPI / Functions), test in the Agent Playground, and inspect run steps.

---

## 11. SDK/API Examples

Using `azure-ai-projects`, agents are managed via `project_client.agents` (creating agents, threads/conversations, runs, and handling tool calls).

---

## 12. Security and Cost Considerations

- **Runaway Loops = Runaway Cost:** Always enforce `max_steps` / token budgets on agent loops.
- **Excessive Agency (OWASP LLM Top 10):** Never give an agent write/delete permissions without least-privilege RBAC and human-in-the-loop (HITL) approval for high-risk actions.

---

## 13. Comparison with Related Technologies

| Pattern | Control Flow | Best For | Risk Profile |
|---|---|---|---|
| **Traditional Code** | 100% Deterministic | Fixed business rules, math | Low risk, brittle on unstructured text |
| **Generative Workflow** | Developer-defined | Predictable multi-step pipelines | Medium cost, predictable path |
| **Single Agent** | Model-driven loop | Dynamic tool selection | Needs step limits & tool controls |
| **Multi-Agent** | Specialized delegation | Complex cross-domain tasks | Higher latency/cost, harder debugging |

---

## 14. Common Mistakes

- Building a complex multi-agent system when a single prompt or a 1-agent-with-2-tools design is simpler, faster, and cheaper.
- Allowing an agent to execute financial or destructive actions autonomously without human approval.

---

## 15. Troubleshooting

- **Agent loops infinitely calling the same tool:** Add clear tool error messages, cap `max_iterations`, and improve tool parameter descriptions.
- **Agent picks the wrong tool:** Clarify tool `description` fields and remove overlapping/redundant tools.

---

## 16. Examination Preparation

- *"Deterministic rules + fixed steps"* → Traditional code / fixed workflow.
- *"Dynamic tool choice + multi-step reasoning"* → AI Agent.
- *"High-risk action (refund, delete, email external)"* → Human-in-the-loop approval + least-privilege tool access.

---

## 17. Practice Questions

### Beginner (5)
1. **What distinguishes an AI Agent from a stateless LLM call?**
   - A) Agents cannot use prompts
   - B) Agents can maintain state/memory, plan steps, and invoke external tools iteratively
   - C) Agents do not use tokens
   - D) Agents only work offline
2. **Which component gives an agent the ability to fetch live data or perform actions?**
   - A) Temperature
   - B) Tools (Function calling / APIs / Search)
   - C) Top-p
   - D) Resource Group
3. **What is short-term memory in an agent?**
   - A) Model weights
   - B) Conversation thread / state across turns
   - C) Hard drive sectors
   - D) Azure billing history
4. **What does Human-in-the-Loop (HITL) mean for agents?**
   - A) Humans write every token manually
   - B) Requiring human review/approval before executing sensitive or high-impact actions
   - C) Disabling logging
   - D) Training models by hand
5. **When is a multi-agent architecture justified?**
   - A) For every "Hello World" app
   - B) When tasks naturally split into distinct specialized roles/domains that benefit from separation of concerns
   - C) To double token costs intentionally
   - D) To avoid using APIs

### Intermediate (5)
6. **Why must every agent loop enforce a maximum iteration or token budget?**
   - A) To prevent infinite tool-calling loops and runaway inference costs
   - B) Because Python cannot loop more than 3 times
   - C) To disable RBAC
   - D) To increase temperature
7. **An agent keeps calling `search_docs` with empty arguments. What is the most likely fix?**
   - A) Increase `temperature` to 1.8
   - B) Improve the tool's JSON schema (`required` fields, clear parameter descriptions) and system instructions
   - C) Delete the Azure subscription
   - D) Switch to TTS
8. **What is "Excessive Agency" in agent security?**
   - A) Using too many Python packages
   - B) Granting an agent overly broad tools or permissions (e.g., unrestricted DB write/delete) without safeguards
   - C) Having fast latency
   - D) Using `DefaultAzureCredential`
9. **Which is easier to debug and has lower latency when steps are known in advance?**
   - A) A deterministic generative workflow
   - B) An autonomous 5-agent swarm
   - C) Unbounded recursion
   - D) Random sampling
10. **What role does a "Reviewer" or "Critic" agent play in a multi-agent system?**
    - A) Deletes logs
    - B) Evaluates/verifies another agent's draft output against policy or accuracy criteria before final delivery
    - C) Manages Azure billing
    - D) Replaces Entra ID

### Advanced Scenario-Based (5)
11. **A finance agent can query account balances and initiate wire transfers. A prompt injection in an email tricks it into attempting a $50,000 transfer. Which two controls prevent loss?**
    - A) Mandatory human approval gate for transfers + least-privilege tool-access controls (separating read vs. write scopes)
    - B) Setting `temperature=0.0` alone
    - C) Increasing `max_tokens`
    - D) Using a smaller embedding model
12. **Your team built a 4-agent system for FAQ answering, but latency is 18 seconds and cost is 5× higher than expected. What should you do?**
    - A) Consolidate into a single agent with an Azure AI Search tool (or a simple RAG pipeline) since specialized multi-agent handoffs aren't needed
    - B) Add a 5th agent
    - C) Increase `top_p`
    - D) Disable caching
13. **An agent fails intermittently when an external ERP API returns HTTP 503. How should the tool wrapper handle this?**
    - A) Crash the entire Python process
    - B) Implement bounded retries with backoff and return a structured, informative error message so the agent can gracefully inform the user or retry
    - C) Expose stack traces and API keys to the user
    - D) Bypass the API
14. **You need an agent to remember a user's preferred language and past support cases across separate sessions weeks apart. What do you need?**
    - A) Only `max_tokens`
    - B) Long-term persistent memory (external database / vector store) keyed by user identity, in addition to per-session thread state
    - C) Higher `temperature`
    - D) Fine-tuning after every chat
15. **How do you evaluate an agent's reliability beyond just final text quality?**
    - A) Evaluate tool-selection accuracy, argument correctness, task completion rate, step count, and safety/policy compliance via trace logs
    - B) Only check HTTP 200 status
    - C) Check only `len(response)`
    - D) Ask the agent if it did a good job without ground truth

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **B** — Agents combine state/memory, planning, and iterative tool use.
2. **B** — Tools connect agents to external data and actions.
3. **B** — Short-term memory is the active conversation thread/state.
4. **B** — HITL requires human confirmation for sensitive actions.
5. **B** — Multi-agent helps when distinct specialized roles/workflows are needed.
6. **A** — Step/token caps prevent infinite loops and cost spikes.
7. **B** — Clear JSON schemas (`required`, descriptions) guide accurate tool arguments.
8. **B** — Excessive Agency is giving an agent unchecked/over-privileged actions.
9. **A** — Fixed workflows are predictable and lower-latency when steps are known.
10. **B** — Reviewer/critic agents check quality, policy, or groundedness.
11. **A** — HITL approval + least-privilege tool scoping stop unauthorized transfers even if prompted.
12. **A** — Don't over-engineer multi-agent when single-agent or RAG suffices.
13. **B** — Graceful retries + structured tool errors allow safe recovery without leaking secrets.
14. **B** — Cross-session memory requires persistent external storage.
15. **A** — Agent evaluation inspects trajectory (tool calls, args, steps) plus final outcome.

</details>

---

## 18. Official Microsoft References

- [Microsoft Foundry Agent Service Overview](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

---

## 19. Revision Summary

- **Agent** = Model + Instructions + Memory + Tools + Planning Loop.
- **Use simplest architecture that works:** Traditional Code → Workflow → Single Agent → Multi-Agent.
- **Security:** Bound iterations, enforce least-privilege tools, and require **HITL approval** for high-impact actions.
