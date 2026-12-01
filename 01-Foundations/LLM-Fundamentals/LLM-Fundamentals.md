# Large Language Model (LLM) Fundamentals

**Module ID:** `FND.02` | **Scope:** Prerequisite Foundation (Supports Domains 1, 2, 4, 5)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Large Language Models (LLMs) and Small Language Models (SLMs) are the core engines behind Microsoft Foundry applications. Understanding **tokens**, **embeddings**, **context windows**, **transformer attention**, and **sampling parameters (`temperature`, `top_p`)** is essential for controlling cost, latency, accuracy, and reliability on Exam AI-103.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Explain **tokenization** and calculate how tokens impact cost and context limits.
- Describe **embeddings** and how vector similarity enables semantic search.
- Explain the **Transformer architecture** and **self-attention** at a conceptual level.
- Configure **temperature** and **top-p** sampling controls appropriately for different tasks.
- Identify **hallucinations**, context-window truncation, and model selection trade-offs.

---

## 3. Prerequisites

- [AI & ML Fundamentals](file:///d:/research/AI-103/01-Foundations/AI-Fundamentals/AI-Fundamentals.md) (`FND.01`).

---

## 4. Detailed Conceptual Explanation

### Tokens & Tokenization
LLMs do not read characters or whole words directly—they read **tokens** (subword units). In English, 1 token ≈ 4 characters or ~0.75 words.
- `"Azure AI Foundry"` → ~3–4 tokens.
- Both **input tokens** (system prompt + conversation history + retrieved RAG chunks + user query) and **output tokens** (model response) are billed and count toward the **context window**.

### Embeddings
An **embedding** is a dense numerical vector (e.g., 1,536 or 3,072 floats) representing the semantic meaning of text. Texts with similar meaning have vectors that point in similar directions (high **cosine similarity**), even if they use different keywords.

### Context Window
The maximum number of tokens (input + output) a model can process in a single request (e.g., 128K tokens). Exceeding it causes truncation or API errors.

### Sampling Controls: Temperature & Top-p
Models output a probability distribution over the entire vocabulary for the next token:
- **Temperature ($T \in [0, 2]$):** Rescales logits before softmax. Low temperature ($0.0–0.2$) sharpens the distribution → deterministic, factual, ideal for JSON extraction and RAG. High temperature ($0.7–1.0+$) flattens it → creative, diverse.
- **Top-p (Nucleus Sampling, $p \in (0, 1]$):** Keeps only the smallest set of top tokens whose cumulative probability $\ge p$. Best practice: tune **either** `temperature` or `top_p`, not both aggressively at once.

---

## 5. Technical Internals

### Transformer Auto-Regressive Loop
1. Input text is split into token IDs.
2. Token IDs are mapped to vectors + positional encodings.
3. **Self-Attention** layers compute relationships between every token and every other token in the context.
4. The output head predicts probabilities for the *next* token.
5. One token is sampled (using `temperature` / `top_p`), appended to the sequence, and repeated until a stop token or `max_tokens` is reached.

```mermaid
flowchart LR
  In["Input Text"] --> Tok["Tokenizer (Subword IDs)"]
  Tok --> Emb["Token + Positional Embeddings"]
  Emb --> Attn["Transformer Blocks<br/>(Self-Attention + Feed-Forward)"]
  Attn --> Logits["Vocabulary Probabilities"]
  Logits --> Samp["Sampling (Temperature / Top-p)"]
  Samp --> Next["Next Token"]
  Next -->|Auto-regressive Loop| Attn
```

---

## 6. Architecture Diagram: Embeddings & Semantic Similarity

```mermaid
flowchart LR
  Q["User Query: 'reset password'"] --> EM1["Embedding Model"]
  D["Doc Chunk: 'How to recover login credentials'"] --> EM2["Embedding Model"]
  EM1 --> V1["Vector [0.12, -0.44, ...]"]
  EM2 --> V2["Vector [0.14, -0.41, ...]"]
  V1 --> Cos["Cosine Similarity (High Match)"]
  V2 --> Cos
```

---

## 7. Azure Services Involved

- **Microsoft Foundry Model Catalog:** Chat/reasoning LLMs (e.g., GPT-4o, GPT-4.1, o-series), SLMs (Phi-4), and Embedding models (`text-embedding-3-large`, `text-embedding-3-small`).
- **Azure AI Search:** Stores and queries embedding vectors at scale.

---

## 8. Real-World Examples

- **Deterministic Extraction (`temperature=0.0`):** Extracting invoice totals into JSON.
- **Creative Marketing (`temperature=0.8`):** Brainstorming product taglines.
- **RAG (`temperature=0.0–0.2`):** Answering HR policy questions strictly from retrieved chunks.

---

## 9. Python Implementation

Local-only Python demonstration of **cosine similarity** and **temperature-scaled sampling** (no Azure cost):

```python
import math
import random

def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)

def softmax_with_temperature(logits: list[float], temperature: float) -> list[float]:
    if temperature <= 0:
        best = max(range(len(logits)), key=lambda i: logits[i])
        return [1.0 if i == best else 0.0 for i in range(len(logits))]
    scaled = [z / temperature for z in logits]
    m = max(scaled)
    exps = [math.exp(z - m) for z in scaled]
    total = sum(exps)
    return [e / total for e in exps]

if __name__ == "__main__":
    v_query = [0.8, 0.2, 0.1]
    v_doc = [0.75, 0.25, 0.12]
    print(f"Cosine similarity: {cosine_similarity(v_query, v_doc):.4f}")

    logits = [2.0, 1.0, 0.1]
    print("T=0.0:", softmax_with_temperature(logits, 0.0))
    print("T=0.5:", [round(p, 3) for p in softmax_with_temperature(logits, 0.5)])
    print("T=1.5:", [round(p, 3) for p in softmax_with_temperature(logits, 1.5)])
```

**Expected Output:**
```text
Cosine similarity: 0.9977
T=0.0: [1.0, 0.0, 0.0]
T=0.5: [0.864, 0.117, 0.019]
T=1.5: [0.543, 0.279, 0.178]
```

---

## 10. Azure Portal Implementation

In **Microsoft Foundry**, open **Playgrounds → Chat** to interactively adjust `Temperature`, `Top-P`, `Max tokens`, and `System message`, and inspect token usage per turn.

---

## 11. SDK/API Examples

When calling `client.chat.completions.create(...)` or `client.responses.create(...)` via `.get_openai_client()`, you pass `temperature=0.0`, `max_tokens=500`, and inspect `response.usage.prompt_tokens` / `completion_tokens`.

---

## 12. Security and Cost Considerations

- **Token Cost:** Output tokens typically cost 3–4× more than input tokens. Always set sensible `max_tokens` and trim unnecessary chat history.
- **Context Stuffing Risk:** Stuffing huge documents into the prompt increases latency, cost, and "lost-in-the-middle" degradation. Use RAG to retrieve only top-$k$ relevant chunks.

---

## 13. Comparison with Related Technologies

| Parameter / Concept | Low Value | High Value |
|---|---|---|
| **Temperature** | Focused, deterministic, repeatable | Creative, diverse, higher hallucination risk |
| **Top-p** | Restricts to highest-probability nucleus | Allows broader tail of vocabulary |
| **LLM vs. SLM** | SLM: lower cost/latency, simpler tasks | LLM: complex reasoning, multi-step synthesis |

---

## 14. Common Mistakes

- Assuming 1 token = 1 word (actually ~0.75 words; code and non-English text use more tokens).
- Using different embedding models for indexing vs. querying (vectors from different models are incompatible!).
- Setting `temperature=1.0` for structured JSON extraction or RAG.

---

## 15. Troubleshooting

- **Truncated JSON output:** Increase `max_tokens` or use structured outputs (`response_format`).
- **Context length exceeded:** Summarize older conversation turns or reduce retrieved RAG chunk count `top_k`.

---

## 16. Examination Preparation

- **Consistency / factual RAG / JSON** → Low `temperature` (`0.0–0.2`).
- **Semantic similarity across synonyms** → Embeddings + vector search.
- **Mismatch between index and query vectors** → Must use the *exact same* embedding model.

---

## 17. Practice Questions

### Beginner (5)
1. **Approximately how many English words equal 100 tokens?**
   - A) 10 words
   - B) 75 words
   - C) 500 words
   - D) 1,000 words
2. **What is an embedding?**
   - A) A compressed ZIP file
   - B) A numerical vector representing semantic meaning
   - C) A firewall policy
   - D) A SQL primary key
3. **Which parameter makes an LLM's output more deterministic?**
   - A) Lowering `temperature` toward `0`
   - B) Increasing `temperature` to `1.8`
   - C) Removing the system prompt
   - D) Increasing `max_tokens`
4. **What does the context window limit?**
   - A) Only the number of images
   - B) Total tokens (input + output) processed in a single request
   - C) Azure subscription count
   - D) Number of VMs
5. **Which architecture powers modern LLMs?**
   - A) Decision Trees
   - B) Transformer (self-attention)
   - C) K-Means Clustering
   - D) Linear Regression

### Intermediate (5)
6. **You index documents with `text-embedding-3-large` (3072 dims) and query with `text-embedding-3-small` (1536 dims). What happens?**
   - A) Search works normally
   - B) Dimension mismatch / invalid similarity comparisons
   - C) Accuracy doubles
   - D) Azure automatically converts them
7. **Why do output tokens typically cost more than input tokens?**
   - A) Input tokens are not processed
   - B) Output tokens are generated sequentially (auto-regressively) one at a time, requiring more memory-bandwidth per token
   - C) Output tokens use encryption
   - D) Input tokens are cached for free always
8. **What does `top_p = 0.9` do?**
   - A) Keeps 90% of the prompt
   - B) Samples only from the smallest set of top tokens whose cumulative probability reaches 90%
   - C) Sets temperature to 0.9
   - D) Limits output to 90 tokens
9. **Which metric is standard for comparing normalized text embeddings?**
   - A) Cosine similarity
   - B) Levenshtein edit distance
   - C) HTTP latency
   - D) Standard deviation
10. **What is a hallucination in an LLM?**
    - A) A network timeout
    - B) Confidently generating plausible-sounding but fabricated or ungrounded information
    - C) A syntax error in Python
    - D) Exceeding TPM quota

### Advanced Scenario-Based (5)
11. **A RAG app retrieves 20 long chunks (40,000 tokens total) per query. Latency is 12s and costs are high. What should you optimize first?**
    - A) Increase `temperature` to 1.5
    - B) Reduce chunk size / `top_k` with hybrid + semantic reranking so only the top 3–5 most relevant chunks enter the context
    - C) Switch to a smaller `max_tokens` of 10
    - D) Disable embeddings
12. **A legal contract analyzer must return identical JSON classifications across repeated runs. Which settings are best?**
    - A) `temperature=0.0` with JSON Schema structured output
    - B) `temperature=1.2` with free-text output
    - C) `top_p=1.0`, `temperature=0.9`
    - D) No system prompt
13. **Users notice the chatbot forgets instructions given at the start of a 200-turn conversation. What is the root cause?**
    - A) The context window was exceeded and older messages were truncated/dropped
    - B) The model weights decayed
    - C) Embeddings expired
    - D) RBAC permissions changed
14. **You need to classify 1 million short product reviews into 3 sentiment buckets with minimal cost. Which model class fits best?**
    - A) Largest reasoning LLM
    - B) Small Language Model (SLM) or Azure AI Language sentiment endpoint
    - C) Video generation model
    - D) Custom speech model
15. **Your team wants to reduce output token costs without hurting answer quality. Which change helps most?**
    - A) Instruct the model to be concise and set an appropriate `max_tokens` cap
    - B) Increase `temperature`
    - C) Duplicate the system prompt
    - D) Use a larger context window

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **B** — 1 token ≈ 0.75 words (100 tokens ≈ 75 words).
2. **B** — Embeddings map text to dense semantic vectors.
3. **A** — Lowering `temperature` concentrates probability on the top token.
4. **B** — Context window covers combined input + output tokens.
5. **B** — Transformers with self-attention power modern LLMs.
6. **B** — Embedding spaces and dimensions must match between indexing and querying.
7. **B** — Auto-regressive decoding generates one token per forward pass, making output tokens compute/memory-bound.
8. **B** — Nucleus sampling (`top_p`) truncates the tail of the probability distribution.
9. **A** — Cosine similarity measures angular closeness of semantic vectors.
10. **B** — Hallucinations are fabricated/ungrounded claims.
11. **B** — Precision retrieval (smaller `top_k` + reranking) cuts input tokens and latency.
12. **A** — `temperature=0.0` + JSON Schema maximizes determinism and structural validity.
13. **A** — Sliding/truncating history drops early turns once context limits are hit.
14. **B** — SLMs or specialized Azure AI Language endpoints are far cheaper/faster for simple classification.
15. **A** — Concise output instructions + `max_tokens` directly reduce costly output tokens.

</details>

---

## 18. Official Microsoft References

- [Generative AI Concepts — Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/models)
- [Azure OpenAI / Foundry Models Quotas & Limits](https://learn.microsoft.com/en-us/azure/ai-services/openai/quotas-limits)

---

## 19. Revision Summary

- **Tokens** = subword units billed on both input and output.
- **Embeddings** = semantic vectors; always use the **same model** for indexing and querying.
- **Temperature / Top-p** = sampling controls (`0.0` for factual/JSON, higher for creative).
- **Context Window** = total input + output token budget per call.
