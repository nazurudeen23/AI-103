# Artificial Intelligence & Machine Learning Fundamentals

**Module ID:** `FND.01` | **Scope:** Prerequisite Foundation (Supports All AI-103 Domains)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Before building generative AI applications and autonomous agents on Microsoft Azure, you need a rock-solid mental model of how Artificial Intelligence (AI), Machine Learning (ML), Deep Learning (DL), and Foundation Models fit together. On Exam AI-103, you are rarely asked to train neural networks from scratch; instead, you are tested on **selecting the right model paradigm**, **understanding training vs. inference trade-offs**, and **distinguishing generative AI from discriminative AI** when designing enterprise architectures.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Distinguish between Artificial Intelligence, Machine Learning, Deep Learning, and Generative AI.
- Compare **discriminative AI** and **generative AI**, and explain when each is appropriate.
- Differentiate **supervised learning**, **unsupervised learning**, and **self-supervised pretraining**.
- Explain **training vs. inference** and how they map to cost, latency, and Azure compute choices.
- Describe what **foundation models** are and how they power Microsoft Foundry workloads.

---

## 3. Prerequisites

- Basic familiarity with software development concepts (inputs, outputs, APIs).
- No prior data science or calculus background is required.

---

## 4. Detailed Conceptual Explanation

### The AI Hierarchy
1. **Artificial Intelligence (AI):** Any technique that enables computers to mimic human intelligence—from rule-based expert systems to modern neural networks.
2. **Machine Learning (ML):** A subset of AI where systems learn patterns from data instead of following explicitly programmed `if/else` rules.
3. **Deep Learning (DL):** A subset of ML using multi-layered artificial neural networks to learn hierarchical representations from raw data (text, images, audio).
4. **Generative AI (GenAI):** A subset of DL that creates *new* content (text, code, images, audio, video) rather than only classifying or predicting labels.

### Discriminative vs. Generative AI
- **Discriminative AI** learns the boundary between classes: $P(y \mid x)$ — *"Given this email text $x$, is it spam ($y=1$) or not ($y=0$)?"* Examples: sentiment classification, fraud detection, object bounding-box detection.
- **Generative AI** learns the underlying data distribution: $P(x)$ or $P(x \mid \text{prompt})$ — *"Given this prompt, generate a coherent reply, image, or JSON object."*

### Learning Paradigms
- **Supervised Learning:** Trained on labeled pairs $(x, y)$, such as support tickets tagged with department names.
- **Unsupervised Learning:** Finds hidden structure in unlabeled data (clustering customer segments, anomaly detection).
- **Self-Supervised Pretraining:** Foundation models (like GPT-4o, Phi-4, Llama) are pretrained on massive unlabeled corpora by predicting the next token or masked tokens, creating a general-purpose base before post-training (instruction tuning / RLHF).

---

## 5. Technical Internals

### Training vs. Inference
- **Training (Offline / Heavy Compute):** Adjusting millions or billions of model weights ($\theta$) via forward passes, loss computation, and backpropagation. Expensive, runs on GPU clusters, happens infrequently (pretraining or fine-tuning).
- **Inference (Online / Production):** Running a frozen model ($\theta$ fixed) on new user input to produce a prediction or generated output. Every API call to Microsoft Foundry is an inference request billed per token or provisioned throughput unit (PTU).

```mermaid
flowchart LR
  subgraph Training["Training Phase (Offline)"]
    D["Labeled / Unlabeled Corpus"] --> FP["Forward Pass"]
    FP --> L["Loss Calculation"]
    L --> BP["Backpropagation & Weight Update"]
    BP --> W["Trained Model Weights"]
  end
  subgraph Inference["Inference Phase (Online in Microsoft Foundry)"]
    W --> M["Deployed Model Endpoint"]
    U["User Prompt / Input"] --> M
    M --> O["Generated Output / Prediction"]
  end
```

---

## 6. Architecture Diagram: Foundation Model Lifecycle in Azure

```mermaid
flowchart TD
  FM["Foundation Model<br/>(Pretrained on Broad Data)"] --> Adapt{"Adaptation Strategy"}
  Adapt -->|Zero-shot / Few-shot| PE["Prompt Engineering"]
  Adapt -->|Private Live Data| RAG["RAG with Azure AI Search"]
  Adapt -->|Style / Domain Behavior| FT["Fine-Tuning (Supervised / DPO)"]
  PE --> App["Microsoft Foundry Application"]
  RAG --> App
  FT --> App
```

---

## 7. Azure Services Involved

- **Microsoft Foundry (Model Catalog):** Hosts foundation models (Azure OpenAI models, Phi SLMs, Llama, Mistral, Cohere) ready for inference or fine-tuning.
- **Azure AI Language / Vision / Document Intelligence:** Prebuilt discriminative & specialized AI services (Foundry Tools) for classification, NER, OCR, and sentiment without managing model weights.
- **Azure Machine Learning (underlying compute):** Used when training custom ML/DL models from scratch (note: AI-103 focuses on *developing apps and agents* with Microsoft Foundry rather than custom PyTorch training).

---

## 8. Real-World Examples

1. **Discriminative:** A bank uses a classifier to flag fraudulent credit card transactions in < 10 ms.
2. **Generative:** A customer support copilot drafts personalized refund explanations grounded in company policy.
3. **Hybrid:** An inbound email is first classified by a lightweight discriminative/SLM router (billing vs. technical) and then routed to a specialized generative agent.

---

## 9. Python Implementation

Below is a local-only Python example (no Azure cost) demonstrating the difference between a **rule-based/discriminative classifier** and a **probabilistic generative sampler**:

```python
import random
from collections import Counter

# 1. Simple Discriminative Keyword Scorer (P(label | text))
def classify_ticket(text: str) -> str:
    tokens = text.lower().split()
    billing_words = {"invoice", "refund", "charge", "payment"}
    tech_words = {"error", "crash", "timeout", "login"}
    b_score = sum(1 for t in tokens if t in billing_words)
    t_score = sum(1 for t in tokens if t in tech_words)
    return "Billing" if b_score >= t_score else "Technical"

# 2. Simple Bigram Generative Model (P(next_token | current_token))
corpus = "azure foundry deploys models azure foundry builds agents".split()
transitions: dict[str, list[str]] = {}
for a, b in zip(corpus, corpus[1:]):
    transitions.setdefault(a, []).append(b)

def generate_text(seed: str, length: int = 5) -> str:
    current = seed
    out = [current]
    for _ in range(length - 1):
        choices = transitions.get(current)
        if not choices:
            break
        current = random.choice(choices)
        out.append(current)
    return " ".join(out)

if __name__ == "__main__":
    print("Classification:", classify_ticket("Need a refund for duplicate invoice charge"))
    print("Generated:", generate_text("azure"))
```

**Expected Output:**
```text
Classification: Billing
Generated: azure foundry builds agents
```

---

## 10. Azure Portal Implementation

In the **Microsoft Foundry portal** (`ai.azure.com`):
1. Navigate to **Model catalog** to browse foundation models (filter by *Task*: Chat completion, Embeddings, Image generation; or *Inference*: Serverless API vs. Managed Compute).
2. Review the model card for **context window**, **supported modalities**, and **licensing**.

---

## 11. SDK/API Examples

Inference in Microsoft Foundry uses `AIProjectClient` (`azure-ai-projects`) and `.get_openai_client()`—covered in detail in Domain 2 and Lab 01.

---

## 12. Security and Cost Considerations

- **Cost:** Pretraining costs millions; fine-tuning costs compute hours + hosting; **prompting + RAG** only pays per-token inference and search storage.
- **Security:** Never send sensitive PII/regulated data to unapproved external endpoints. Microsoft Foundry deployments run inside your Azure subscription boundary with Entra ID RBAC and private networking options.

---

## 13. Comparison with Related Technologies

| Dimension | Discriminative AI | Generative AI |
|---|---|---|
| **Goal** | Predict label / score $P(y \mid x)$ | Generate new content $P(x \mid \text{prompt})$ |
| **Output** | Class, number, bounding box | Text, JSON, code, image, audio |
| **Latency & Cost** | Typically lower | Higher (auto-regressive token generation) |
| **Azure Example** | Azure AI Language Sentiment, Custom Vision | Azure OpenAI GPT-4o, Phi-4, Sora |

---

## 14. Common Mistakes

- Using an expensive frontier LLM for a simple binary classification task where a Small Language Model (SLM) or Azure AI Language classifier is faster and 10x cheaper.
- Confusing **fine-tuning** (teaching style/format) with **RAG** (supplying up-to-date facts).

---

## 15. Troubleshooting

- **High latency in production:** Check if you are running a large reasoning model synchronously for a task that a smaller discriminative or SLM model can handle.
- **Outdated facts in model output:** Foundation models have a training knowledge cutoff; connect a retrieval pipeline (RAG) rather than retraining.

---

## 16. Examination Preparation

On AI-103, look for keywords:
- *"Predict category / detect anomaly / classify"* → Discriminative / Classifier / SLM.
- *"Draft response / synthesize summary / generate JSON"* → Generative AI.
- *"Minimize cost and latency for simple routing"* → Small Language Model (SLM).

---

## 17. Practice Questions

### Beginner (5)
1. **Which statement best defines Deep Learning?**
   - A) Rule-based expert systems
   - B) A subset of Machine Learning using multi-layered neural networks
   - C) SQL database indexing
   - D) Manual feature engineering only
2. **What is the primary output of a discriminative model?**
   - A) A newly synthesized image
   - B) A predicted label or probability over predefined classes
   - C) A multi-turn conversation
   - D) A Python script
3. **Which phase updates the weights of a neural network?**
   - A) Inference
   - B) Training
   - C) Tokenization
   - D) Serialization
4. **What is a Foundation Model?**
   - A) A small regex script
   - B) A large model pretrained on broad data that can be adapted to many downstream tasks
   - C) An Azure Resource Group
   - D) A firewall rule
5. **Which learning paradigm requires labeled input-output pairs?**
   - A) Unsupervised learning
   - B) Supervised learning
   - C) Random sampling
   - D) Caching

### Intermediate (5)
6. **You need to cluster 100,000 unlabeled customer support logs into emerging themes. Which paradigm is this?**
   - A) Supervised classification
   - B) Unsupervised learning
   - C) Reinforcement learning
   - D) Image inpainting
7. **Why do foundation models use self-supervised pretraining?**
   - A) To avoid needing GPUs
   - B) To learn rich language/world representations from massive unlabeled text without manual labeling
   - C) To eliminate inference costs
   - D) To bypass Azure RBAC
8. **During inference in Microsoft Foundry, what happens to model weights?**
   - A) They are updated on every user prompt
   - B) They remain frozen while computing outputs
   - C) They are deleted after each call
   - D) They are converted to CSV
9. **Which approach is best when your enterprise data changes every hour?**
   - A) Pretrain a new foundation model hourly
   - B) Use a frozen foundation model with RAG
   - C) Fine-tune every hour
   - D) Disable inference
10. **A model predicts `P(fraud | transaction_features)`. What type of model is this?**
    - A) Generative
    - B) Discriminative
    - C) Diffusion
    - D) Text-to-speech

### Advanced Scenario-Based (5)
11. **An enterprise processes 50,000 support emails/day. Each email must be tagged into one of 6 categories in < 50 ms at minimal cost, and only 5% require a drafted reply. What architecture should you recommend?**
    - A) Send all 50,000 emails to the largest frontier LLM
    - B) Use a lightweight classifier/SLM for tagging, and invoke the larger LLM only for the 5% requiring drafted replies
    - C) Fine-tune a video model
    - D) Run manual human tagging
12. **A team complains that their fine-tuned LLM still hallucinates yesterday's product prices. Why?**
    - A) Fine-tuning updates style/behavior on historical training data, not live external facts; they need RAG
    - B) Inference froze the wrong GPU
    - C) They used supervised learning instead of unsupervised learning
    - D) Temperature was set to 0
13. **You are designing an Azure AI solution for a regulated healthcare client. They ask whether user prompts sent to their Foundry deployment retrain the base Microsoft/OpenAI model. What is the accurate answer?**
    - A) Yes, every prompt updates the global foundation model
    - B) No, inference uses frozen weights and customer data is not used to retrain the base foundation models
    - C) Only if `temperature > 0.5`
    - D) Only when using Python
14. **A startup wants to build an MVP document Q&A app in 1 week with no labeled training dataset. Which strategy fits best?**
    - A) Pretrain a custom 70B LLM from scratch
    - B) Use a pretrained foundation model in Microsoft Foundry with prompt engineering and RAG
    - C) Collect 1 million labeled pairs first
    - D) Build a rule-based regex engine
15. **Your system uses an SLM for intent routing and a frontier LLM for complex synthesis. How does this impact training vs. inference?**
    - A) Both models are trained on every request
    - B) Both run inference only, optimizing cost and latency by matching model capacity to task complexity
    - C) The SLM runs training while the LLM runs inference
    - D) It doubles the context window

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **B** — Deep learning uses multi-layered neural networks. (A is classic AI; C/D are not DL).
2. **B** — Discriminative models predict labels/probabilities $P(y \mid x)$. (A/C/D are generative outputs).
3. **B** — Training updates weights via backpropagation; inference keeps weights frozen.
4. **B** — Foundation models are broad pretrained models adaptable to many tasks.
5. **B** — Supervised learning requires labeled $(x, y)$ pairs.
6. **B** — Discovering structure in unlabeled data is unsupervised learning.
7. **B** — Self-supervised pretraining learns from unlabeled corpora via next-token/masked prediction.
8. **B** — Inference runs forward passes with frozen weights.
9. **B** — RAG injects fresh external data at inference time without retraining.
10. **B** — Modeling $P(y \mid x)$ is discriminative.
11. **B** — Tiered routing (SLM/classifier → LLM only when needed) optimizes cost and latency.
12. **A** — Fine-tuning is not a live knowledge store; RAG solves data freshness.
13. **B** — Inference does not retrain base models; customer data stays within Azure privacy guarantees.
14. **B** — Foundation models + RAG enable rapid delivery without custom pretraining.
15. **B** — Both execute inference; routing matches model size to task complexity.

</details>

---

## 18. Official Microsoft References

- [Fundamental AI Concepts — Microsoft Learn](https://learn.microsoft.com/en-us/training/modules/get-started-ai-fundamentals/)
- [Microsoft Foundry Documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)

---

## 19. Revision Summary

- **AI > ML > DL > GenAI** (nested subsets).
- **Discriminative** predicts $P(y \mid x)$; **Generative** creates $P(x \mid \text{prompt})$.
- **Training** updates weights (expensive, offline); **Inference** uses frozen weights (per-token/PTU cost, online).
- **Foundation Models** are adapted via **Prompting**, **RAG** (fresh facts), or **Fine-Tuning** (behavior/format).
