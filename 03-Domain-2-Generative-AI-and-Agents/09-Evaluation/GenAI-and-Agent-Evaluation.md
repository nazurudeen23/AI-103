# GenAI & Agent Evaluation (Objectives D2.1.12 – D2.1.17, D2.2.23, D2.2.24)

**Domain:** 2 — Implement generative AI and agentic solutions (30–35%)  
**Subdomains:** 2.1 & 2.2  
**Objectives Covered:** `D2.1.12`–`D2.1.17`, `D2.2.23`, `D2.2.24` (8 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
You cannot ship or maintain production AI systems on "vibes." Microsoft Foundry provides **automated AI evaluators (`azure-ai-evaluation`)** to measure **model/application quality**, **hallucinations (groundedness)**, **relevance**, **safety**, and **agent tool/error analysis** systematically.

## 2. Learning Objectives
- Perform **model evaluation** and **application evaluation** (`D2.1.12`, `D2.1.13`).
- Detect **fabricated responses and hallucinations** (`D2.1.14`).
- Evaluate **relevance**, **response quality**, and **safety** (`D2.1.15`–`D2.1.17`).
- Perform **agent evaluation** and **agent error analysis** (`D2.2.23`, `D2.2.24`).

## 3. Prerequisites
- [RAG Architecture](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/03-RAG/RAG-Architecture-and-Implementation.md)
- [Foundry Agents](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/05-Agents/Foundry-Agents-and-Memory.md)

## 4. Detailed Conceptual Explanation
- **Built-in Foundry Evaluators (`azure-ai-evaluation`):**
  - *RAG / Quality:* **Groundedness** (detects hallucinations not supported by retrieved context), **Relevance** (answers the user's question), **Coherence**, **Fluency**, **Retrieval** (chunk relevance).
  - *NLP / Exact:* F1-score, BLEU, ROUGE, Exact Match (for deterministic extraction).
  - *Safety:* Hate/Unfairness, Sexual, Violence, Self-Harm, Protected Material, Indirect Attack.
  - *Agent-Specific:* **Intent Resolution**, **Tool Call Accuracy** (did it pick the right tool and valid args?), **Task Adherence**.
- **Agent Error Analysis (`D2.2.24`):** Categorize failures into: (1) Retrieval miss, (2) Wrong tool selected, (3) Invalid tool arguments, (4) Tool API runtime error, (5) Hallucination/Groundedness failure.

## 5. Technical Internals
```mermaid
flowchart LR
  Data["Golden Test Dataset<br/>(query, context, ground_truth)"] --> App["GenAI App / Agent"]
  App --> Out["Response + Tool Calls + Traces"]
  Out --> Eval["Foundry Evaluators<br/>(LLM-as-a-Judge + Deterministic)"]
  Data --> Eval
  Eval --> Score["Scores (1-5) + Pass/Fail<br/>(Groundedness, Relevance, Tool Accuracy, Safety)"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry Evaluation** (`azure-ai-evaluation` SDK + Portal Evaluation Dashboard)

## 8. Real-World Examples
- Running `GroundednessEvaluator` and `ToolCallAccuracyEvaluator` in CI/CD on 50 golden cases before promoting a prompt change.

## 9. Python Implementation
See [Lab 12: Evaluation & Monitoring](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-12-Evaluation-and-Monitoring/README.md) for executable quality, groundedness, and agent error-analysis evaluation code.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Evaluation** → **+ New evaluation**: select dataset, target deployment/agent, and quality/safety evaluators, then compare runs side by side.

## 11. SDK/API Examples
`from azure.ai.evaluation import evaluate, GroundednessEvaluator, RelevanceEvaluator, ToolCallAccuracyEvaluator`

## 12. Security and Cost Considerations
- LLM-as-a-Judge evaluators consume tokens on every test row—use a fast/cost-effective judge deployment or smoke subsets on PRs, and full suites pre-release.

## 13. Comparison with Related Technologies
| Metric | Measures | Detects |
|---|---|---|
| **Groundedness** | Response vs. Retrieved Context | **Hallucinations / Fabrications** |
| **Relevance** | Response vs. User Query | Off-topic or unhelpful answers |
| **Tool Call Accuracy** | Tool + Args vs. Expected | Wrong tool / malformed params |
| **Safety Evaluators** | Harm & Attack resilience | Policy / jailbreak failures |

## 14. Common Mistakes
- Using `Coherence` alone to test RAG (a hallucinated answer can be 5/5 coherent!).
- Evaluating without a ground-truth or context dataset.

## 15. Troubleshooting
- **Low Groundedness, High Relevance:** Retrieval worked, but the LLM added outside facts—tighten grounding prompt and set `temperature=0.0`.
- **Low Relevance, High Groundedness:** Retrieval returned wrong chunks—fix chunking or switch to Hybrid + Semantic Search.

## 16. Examination Preparation
- *"Detect fabricated facts not in retrieved context"* → **Groundedness evaluator**.
- *"Did the agent pick the right function and arguments?"* → **Tool Call Accuracy evaluator**.

## 17. Practice Questions
### Beginner (5)
1. Which evaluator specifically detects hallucinations in RAG outputs? A) Groundedness B) Fluency C) Latency D) TPM
2. Which evaluator checks if the response actually addresses the user's question? A) Relevance B) File size C) RBAC D) Temperature
3. What does `ToolCallAccuracyEvaluator` check in an agent? A) Whether the agent selected the right tool and valid parameters B) GPU memory C) DNS resolution D) Token price
4. Why can't `Fluency` alone validate a RAG system? A) Fluent text can still be completely fabricated (ungrounded) B) Fluency requires images C) Fluency is only for SQL D) Fluency costs 100x
5. Which Python package provides Microsoft Foundry's built-in evaluators? A) `azure-ai-evaluation` B) `numpy` C) `flask` D) `sqlite3`
### Intermediate (5)
6. A RAG system scores 4.8/5 on Groundedness but 2.1/5 on Relevance. What is likely broken? A) Retrieval is returning off-topic chunks, so the LLM faithfully summarizes irrelevant text B) `temperature` is 0 C) Safety filters are on D) Too many GPUs
7. A RAG system scores 4.5/5 on Relevance but 1.9/5 on Groundedness. What is the issue? A) The LLM is answering from pretraining memory / fabricating details not in the retrieved context B) Search index is empty C) `max_tokens` is too high D) Network timeout
8. What is "LLM-as-a-Judge"? A) Using an evaluator LLM with a structured rubric to score application outputs at scale B) Letting an LLM deploy itself C) Replacing Python tests D) Disabling human review
9. During agent error analysis, 30% of failures happen because the agent passes `"Seattle, WA"` instead of `"SEA"` airport code. What category is this? A) Invalid tool argument / schema ambiguity B) Safety violation C) Network outage D) Model drift
10. When should safety evaluations run? A) Pre-deployment (CI/CD + red-teaming) and continuously on production samples B) Only after an incident C) Never D) Only in `.venv`
### Advanced Scenario-Based (5)
11. You swap your RAG embedding model and want to prove it improved end-to-end quality before deploying. What should you run? A) `azure.ai.evaluation.evaluate()` comparing baseline vs. candidate runs on Retrieval, Groundedness, and Relevance over a golden dataset B) Manual check of 2 queries C) Check `pip list` D) Increase `temperature`
12. Your agent fails 15% of multi-step tasks. How do you perform systematic agent error analysis? A) Inspect OpenTelemetry traces and categorize failures by stage (intent resolution, tool selection, argument schema, tool execution error, synthesis groundedness) B) Raise `max_tokens` C) Switch to a video model D) Delete logs
13. You need deterministic evaluation for an invoice JSON extractor (`vendor`, `total`, `date`). Which evaluators fit best? A) Deterministic schema/field exact-match & F1 evaluators rather than subjective fluency scores B) Creative writing rubric C) Image captioning D) TTS
14. An LLM-as-a-Judge evaluator gives inconsistent scores across runs. How do you stabilize it? A) Use `temperature=0.0` on the judge model, clear rubric anchors (1–5), and calibrate against human-labeled examples B) Set `temperature=1.5` C) Remove the rubric D) Use random sampling
15. A stakeholder asks whether your chatbot resists indirect prompt injection in retrieved documents. Which evaluation proves it? A) Automated adversarial/red-teaming safety evaluation with indirect-attack test cases + Prompt Shields verification B) Fluency score C) Token count D) Latency check

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Evaluate Generative AI Apps with `azure-ai-evaluation`](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/evaluate-sdk)

## 19. Revision Summary
- **Groundedness** = hallucinations; **Relevance** = answers the query; **Tool Call Accuracy** = agent tool/arg quality.
- **High Groundedness + Low Relevance** → fix retrieval; **Low Groundedness + High Relevance** → fix grounding prompt/`temperature=0`.
