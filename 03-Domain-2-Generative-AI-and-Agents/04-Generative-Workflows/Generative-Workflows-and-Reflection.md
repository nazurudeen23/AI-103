# Generative Workflows, Reflection, & Reasoning Evaluation (Objectives D2.1.09 – D2.1.11, D2.3.05 – D2.3.07)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomains:** 2.1 & 2.3  
**Objectives Covered:** `D2.1.09`, `D2.1.10`, `D2.1.11`, `D2.3.05`, `D2.3.06`, `D2.3.07` (6 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Not every problem needs an autonomous agent. **Generative workflows** chain deterministic steps (classify → retrieve → draft → critique → format), while **model reflection** and **self-critique loops** improve output reliability. Crucially, AI-103 distinguishes **internal model reasoning** (private chain-of-thought) from **observable application outputs** and valid evaluation techniques.

## 2. Learning Objectives
- Design **generative workflows**, **tool-augmented workflows**, and **multistep reasoning pipelines** (`D2.1.09`–`D2.1.11`).
- Implement **model reflection** and **self-critique loops** (`D2.3.05`, `D2.3.07`).
- Evaluate **reasoning and intermediate outputs** *without* requiring disclosure of private chain-of-thought (`D2.3.06`).

## 3. Prerequisites
- [Prompt Engineering & Sampling](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/02-Prompt-Engineering/Prompt-Engineering-and-Sampling.md)

## 4. Detailed Conceptual Explanation
- **Workflow vs. Agent:** In a workflow, *Python code* orchestrates fixed steps (`Step 1 -> Step 2 -> Step 3`), optionally calling tools between LLM steps (`D2.1.10`).
- **Multistep Reasoning & Reflection (`D2.1.11`, `D2.3.05`, `D2.3.07`):**
  - *Generator → Critic/Reflector → Refiner:* Step 1 drafts an answer/code; Step 2 (a critic prompt or separate model) checks against a rubric (policy, syntax, groundedness); Step 3 refines if needed (bounded to 1–2 loops).
- **Internal Reasoning vs. Observable Outputs (`D2.3.06`):**
  - Reasoning models (e.g., o-series) perform hidden internal reasoning tokens before answering.
  - **Never** treat exposing private raw chain-of-thought (CoT) as an application requirement—it leaks internal heuristics, can be unfaithful, and bloats UX.
  - Instead, evaluate **observable intermediate artifacts** (structured plan JSON, tool call arguments, SQL queries generated, critic scores, and final outputs) against ground truth or rubrics!

## 5. Technical Internals
```mermaid
flowchart LR
  In["Input Task"] --> Gen["1. Generator Step<br/>(Produce Draft + Structured Plan)"]
  Gen --> Tool["2. Deterministic Validator / Tool<br/>(Schema / SQL / Policy Check)"]
  Tool --> Crit["3. Self-Critique / Reflection<br/>(Evaluate Observable Output)"]
  Crit -->|Pass| Out["Final Output"]
  Crit -->|Fail & Loops < Max| Gen
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry** (Reasoning & Chat models, Evaluations, Tracing)

## 8. Real-World Examples
- **NL-to-SQL Pipeline:** Step 1 generates SQL; Step 2 runs `EXPLAIN` / read-only syntax validator; Step 3 (if error) feeds the SQL error back to the model to self-correct before returning results.

## 9. Python Implementation
```python
def reflection_loop(draft_fn, critique_fn, max_iters: int = 2) -> str:
    feedback = ""
    draft = ""
    for _ in range(max_iters):
        draft = draft_fn(feedback)
        passed, feedback = critique_fn(draft)
        if passed:
            return draft
    return draft
```

## 10. Azure Portal Implementation
Use **Microsoft Foundry Tracing** to inspect each workflow step's observable inputs, tool calls, and outputs.

## 11. SDK/API Examples
Combine sequential `openai_client.chat.completions.create(...)` calls with Pydantic validation and bounded `for` loops.

## 12. Security and Cost Considerations
- Self-critique doubles or triples token usage—cap `max_iters=2` and only trigger reflection on high-stakes tasks or failed deterministic checks.

## 13. Comparison with Related Technologies
| Approach | Control Flow | Cost | Best For |
|---|---|---|---|
| **Single Prompt** | 1 call | Lowest | Simple tasks |
| **Generative Workflow + Reflection** | Deterministic Python code | Medium | Predictable multi-step pipelines, code/SQL validation |
| **Autonomous Agent** | Model decides steps | Higher | Open-ended dynamic tool selection |

## 14. Common Mistakes
- Asking a model to "reveal your internal chain-of-thought" to end users as a compliance/audit mechanism (use **observable step outputs + provenance** instead!).
- Unbounded reflection loops that spin forever.

## 15. Troubleshooting
- **Critic rejects valid drafts repeatedly:** Make critic rubrics concrete (e.g., deterministic schema/unit-test checks + clear rubric).

## 16. Examination Preparation
- *"Predictable multi-step pipeline with validation"* → **Generative workflow + self-critique loop**.
- *"Evaluate reasoning model quality"* → Evaluate **observable intermediate outputs and final accuracy**, NOT private raw CoT disclosure.

## 17. Practice Questions
### Beginner (5)
1. What is a self-critique (reflection) loop? A) Evaluating and refining a draft output before returning it B) Training weights C) Deleting logs D) Setting `temperature=2`
2. Who controls the execution order in a generative workflow? A) Developer's application code B) Random sampling C) DNS D) Key Vault
3. Should applications require disclosing a reasoning model's private internal chain-of-thought to users? A) No—evaluate observable intermediate/final outputs instead B) Yes, always C) Only for SLMs D) Only in `.env`
4. Why cap reflection loops (e.g., `max_iters=2`)? A) Prevent runaway latency and token costs B) Python limitation C) Disable RBAC D) Enable TTS
5. What is a tool-augmented workflow? A) A fixed workflow that invokes deterministic tools/validators between LLM steps B) A model with no prompts C) Pure SQL D) Image compression
### Intermediate (5)
6. In an NL-to-SQL pipeline, what is the strongest intermediate validator before returning results? A) Deterministic SQL parser / `EXPLAIN` / read-only dry run B) Asking the LLM "are you sure?" C) Raising `temperature` D) Removing schemas
7. When is a deterministic workflow better than an autonomous agent? A) When the sequence of steps is known upfront and predictability/latency matter B) Never C) When you want random tool order D) Only for images
8. How do you evaluate a multi-step reasoning pipeline? A) Inspect observable intermediate artifacts (plans, tool args, sub-outputs) + final task accuracy against ground truth B) Demand raw hidden CoT C) Check HTTP 200 only D) Count lines of code
9. What happens if the Generator and Critic share identical vague prompts? A) Critic may rubber-stamp errors; pair deterministic checks with explicit rubric criteria B) Accuracy hits 100% C) Cost drops to $0 D) Latency becomes 0ms
10. Why use a stronger model for Critique and a faster SLM for Drafting? A) Balances speed/cost with high-precision verification B) Doubles errors C) Breaks JSON D) Disables tracing
### Advanced Scenario-Based (5)
11. A compliance team asks to "log the reasoning model's private raw chain-of-thought for auditors." What is the correct architectural response? A) Log observable intermediate artifacts (retrieved doc IDs/provenance, structured decision JSON, tool inputs/outputs, and evaluator scores) without relying on private raw CoT disclosure B) Disable logging C) Expose raw hidden tokens to end users D) Switch to `temperature=2.0`
12. A code-generation workflow produces Python that fails syntax/linting 15% of the time. How should you add reflection? A) Run `ast.parse`/pytest deterministically in Python; if it fails, feed the exact traceback into a bounded 1–2 step refinement call B) Increase `temperature` C) Ask the user to fix it D) Remove `max_tokens`
13. A 4-step workflow takes 14 seconds because all 4 steps run sequentially even though Steps 2 and 3 are independent. How do you optimize? A) Run Steps 2 and 3 concurrently with `asyncio.gather()` B) Merge into 10 steps C) Lower `max_tokens` to 5 D) Disable async
14. Your self-critique loop improves accuracy from 82% to 94% but doubles token cost. How do you keep accuracy while cutting cost? A) Run the critique step only when deterministic confidence/schema/heuristic checks flag a potential issue B) Remove critique completely C) Set `temperature=1.5` D) Use PTU for dev
15. Which workflow pattern best enforces strict business rules alongside LLM flexibility? A) Hybrid: LLM handles unstructured extraction/drafting, while deterministic Python rules engine validates thresholds and routing B) LLM-only for math and compliance gates C) Regex-only D) Unbounded agent

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Reasoning Models & Best Practices — Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/reasoning)

## 19. Revision Summary
- **Workflows** = code-controlled steps; **Reflection** = bounded draft → deterministic/critic check → refine.
- Evaluate **observable intermediate & final outputs**—never treat private CoT disclosure as a requirement.
