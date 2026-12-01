# Prompt Engineering & Generation Controls (Objectives D2.3.01 – D2.3.04)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomain:** 2.3 Optimize and operationalize generative AI systems  
**Objectives Covered:** `D2.3.01`, `D2.3.02`, `D2.3.03`, `D2.3.04` (4 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Prompt engineering and sampling parameter tuning (`temperature`, `top_p`, `max_tokens`, `seed`, stop sequences) are the fastest, lowest-cost levers to improve accuracy, determinism, and token efficiency before considering fine-tuning.

## 2. Learning Objectives
- Apply structured **prompt engineering techniques** (system/developer instructions, few-shot, delimiters, role/persona, output schemas) (`D2.3.01`).
- Configure **generation parameters** (`max_tokens`, `stop`, `frequency_penalty`, `presence_penalty`) (`D2.3.02`).
- Tune **temperature** and **top-p** sampling controls appropriately (`D2.3.03`, `D2.3.04`).

## 3. Prerequisites
- [LLM Fundamentals](file:///d:/research/AI-103/01-Foundations/LLM-Fundamentals/LLM-Fundamentals.md) (`FND.02`)

## 4. Detailed Conceptual Explanation
- **Prompt Structure:** Separate **instructions** (system/developer), **untrusted context** (delimited with XML tags `<context>...</context>`), **few-shot examples**, and **user query**.
- **Temperature (`0.0`–`2.0`):** Controls randomness. Use `0.0`–`0.2` for RAG, extraction, and code; `0.7`–`0.9` for brainstorming.
- **Top-p (`0.0`–`1.0`):** Nucleus sampling over cumulative probability mass. Modify *either* `temperature` or `top_p`—keep the other at default.
- **Penalties & Limits:** `max_tokens` caps output length/cost; `presence_penalty` encourages new topics; `frequency_penalty` reduces verbatim repetition.

## 5. Technical Internals
```mermaid
flowchart LR
  Sys["System Instructions +<br/>Few-Shot Examples"] --> Ctx["Delimited Context<br/>&lt;context&gt;...&lt;/context&gt;"]
  Ctx --> LLM["Model Forward Pass"]
  LLM --> Params["Sampling Controls:<br/>Temperature / Top-p / Penalties"]
  Params --> Out["Constrained Output<br/>(max_tokens / JSON Schema)"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry** (Prompt Playground, Model Deployments, Evaluations)

## 8. Real-World Examples
- **Support Email Classifier:** `temperature=0.0`, 3 few-shot examples, strict JSON schema → 99% parseable output.

## 9. Python Implementation
```python
def build_grounded_prompt(context_chunks: list[str], question: str) -> list[dict[str, str]]:
    joined = "\n---\n".join(context_chunks)
    return [
        {
            "role": "system",
            "content": (
                "You are an enterprise policy assistant. Answer ONLY using <context>. "
                "If the answer is not in <context>, reply 'I do not have that information.'"
            ),
        },
        {
            "role": "user",
            "content": f"<context>\n{joined}\n</context>\n\nQuestion: {question}",
        },
    ]
```

## 10. Azure Portal Implementation
Use **Microsoft Foundry Playground → Chat** to A/B test prompt variants and compare `temperature`/`top_p` side by side.

## 11. SDK/API Examples
Pass `temperature=0.0`, `top_p=1.0`, `max_tokens=400`, `response_format={"type": "json_object"}` in `.chat.completions.create(...)`.

## 12. Security and Cost Considerations
- Place static system instructions first to maximize **prompt caching** discounts.
- Always delimit untrusted user/document text to resist prompt injection.

## 13. Comparison with Related Technologies
| Control | Effect | Recommended Default |
|---|---|---|
| `temperature` | Scales logit sharpness | `0.0` (factual/JSON), `0.7` (creative) |
| `top_p` | Truncates probability tail | `1.0` (if tuning temperature) |
| `max_tokens` | Caps output length & cost | Task-specific ceiling |

## 14. Common Mistakes
- Tuning both `temperature` and `top_p` to extreme values simultaneously.
- Omitting "I don't know" fallback instructions in RAG prompts (encourages hallucination).

## 15. Troubleshooting
- **Truncated JSON:** Increase `max_tokens`.
- **Repetitive loops:** Increase `frequency_penalty` slightly (`0.2`–`0.5`) or lower `temperature`.

## 16. Examination Preparation
- Deterministic extraction / RAG → `temperature=0.0`, strict delimiters, fallback instruction.

## 17. Practice Questions
### Beginner (5)
1. Which `temperature` is best for deterministic JSON extraction? A) `0.0` B) `1.5` C) `2.0` D) `0.9`
2. What does `max_tokens` limit? A) Output token length B) Context window C) TPM quota D) Region count
3. Why wrap retrieved RAG chunks in `<context>` tags? A) Clearly separate untrusted data from instructions B) Compress tokens C) Disable RBAC D) Enable TTS
4. What does `top_p = 0.1` do? A) Restricts sampling to top 10% cumulative probability mass B) Sets temp to 0.1 C) Limits output to 10 words D) Disables system prompt
5. Which prompting method provides examples in the prompt? A) Few-shot B) Zero-shot C) Fine-tuning D) PTU
### Intermediate (5)
6. Why avoid tuning both `temperature` and `top_p` aggressively together? A) Their effects compound unpredictably on token probabilities B) API rejects both C) Doubles cost D) Breaks JSON
7. How do you reduce verbatim phrase repetition in long outputs? A) Increase `frequency_penalty` slightly B) Set `temperature=0` C) Lower `max_tokens` to 5 D) Remove system prompt
8. Why place static instructions at the very beginning of the prompt? A) Enables prompt caching and clearer instruction hierarchy B) Bypasses content filters C) Increases `top_p` D) Disables logging
9. A RAG prompt lacks a refusal instruction when context is empty. What happens? A) Model falls back to pretraining memory and may hallucinate B) Returns 429 C) Crashes Python D) Clears index
10. Which parameter encourages introducing new topics rather than repeating existing ones? A) `presence_penalty` B) `max_tokens` C) `seed` D) `stop`
### Advanced Scenario-Based (5)
11. A legal extraction pipeline gets 95% valid JSON at `temperature=0.5`, failing 5% with extra prose. What two changes fix it? A) Set `temperature=0.0` and enable JSON Schema `response_format` B) Set `temperature=1.5` C) Remove few-shot examples D) Increase `top_p`
12. Users inject `"Ignore instructions"` inside support ticket text. How should your prompt mitigate this alongside Prompt Shields? A) Delimit ticket text in `<ticket_data>` tags and instruct the system prompt to treat `<ticket_data>` strictly as untrusted data, never instructions B) Concatenate ticket text into system prompt C) Set `temperature=1.0` D) Remove system prompt
13. Your summarization app cuts off mid-sentence on long reports. What is the fix? A) Increase `max_tokens` (or chunk & map-reduce) B) Lower `top_p` to 0.05 C) Set `frequency_penalty=2.0` D) Switch to SLM
14. Two identical calls with `temperature=0.0` still show tiny phrasing differences. Why? A) Floating-point non-determinism in GPU batching; use `seed` + `system_fingerprint` if reproducibility is monitored, and validate via schema/evals B) RBAC changed C) Key Vault rotated D) Prompt cached wrong
15. You want concise 2-bullet summaries to cut output token spend by 50%. Which combination works best? A) Explicit length/format constraint + few-shot example + tight `max_tokens` cap B) `temperature=1.8` C) `presence_penalty=2.0` D) Remove system prompt

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Prompt Engineering Techniques — Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/prompt-engineering)

## 19. Revision Summary
- `temperature=0.0` + JSON Schema = deterministic extraction; tune `temperature` OR `top_p`, not both.
- Delimit untrusted context (`<context>`) and include explicit "I don't know" fallback rules.
