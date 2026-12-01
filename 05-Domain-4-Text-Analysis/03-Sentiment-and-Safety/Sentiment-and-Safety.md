# Sentiment, Tone, Safety, & Sensitive-Content Detection (Objectives D4.1.07 – D4.1.10)

**Domain:** 4 — Implement text analysis solutions (10–15%)  
**Subdomain:** 4.1 Apply language-model text analysis  
**Objectives Covered:** `D4.1.07`, `D4.1.08`, `D4.1.09`, `D4.1.10` (4 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Before acting on user-generated text or publishing AI-generated responses, applications must detect **sentiment** (positive/negative/neutral), **nuanced tone** (frustrated, sarcastic, urgent), **safety issues** (hate, violence, self-harm, jailbreaks), and **sensitive content** (PII, PHI, secrets).

## 2. Learning Objectives
- Perform **sentiment analysis** (`D4.1.07`) and **tone detection** (`D4.1.08`).
- Detect **safety issues** (`D4.1.09`) and **sensitive content** (`D4.1.10`) in text.

## 3. Prerequisites
- [Language-Model Text Analysis](file:///d:/research/AI-103/05-Domain-4-Text-Analysis/01-Text-Analysis/Language-Model-Text-Analysis.md)

## 4. Detailed Conceptual Explanation
- **Sentiment Analysis (`D4.1.07`):** Azure AI Language `analyze_sentiment` provides document- and sentence-level sentiment (`positive`, `neutral`, `negative`, `mixed`) plus **opinion mining** (aspect-based sentiment: e.g., *"food was great, service was slow"*).
- **Tone Detection (`D4.1.08`):** SLMs/LLMs excel at nuanced tone beyond polarity (`frustrated`, `sarcastic`, `empathetic`, `urgent`) using structured JSON classification.
- **Safety Issue Detection (`D4.1.09`):** Azure AI Content Safety `analyze_text` + Prompt Shields screen for harm categories and prompt injections.
- **Sensitive-Content Detection (`D4.1.10`):** Azure AI Language **PII detection** (`recognize_pii_entities` with `domain="phi"` for healthcare) detects and redacts SSNs, credit cards, emails, and medical IDs.

## 5. Technical Internals
```mermaid
flowchart LR
  Txt["Inbound Text"] --> PII["1. PII / Sensitive Content<br/>(Azure AI Language)"]
  PII --> Safe["2. Safety & Prompt Shield<br/>(Azure AI Content Safety)"]
  Safe --> Sent["3. Sentiment & Tone<br/>(AI Language / SLM)"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Language** (`analyze_sentiment` with `show_opinion_mining=True`, `recognize_pii_entities`)
- **Azure AI Content Safety** (`analyze_text`, Prompt Shields)
- **Microsoft Foundry SLMs** (Nuanced tone classification)

## 8. Real-World Examples
- **Contact Center Escalation:** Opinion mining flags negative sentiment on `"billing"`, SLM detects `"furious/urgent"` tone, and PII redacts credit card numbers before storing logs.

## 9. Python Implementation
See [Lab 09: Text & Speech](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-09-Text-and-Speech/README.md).

## 10. Azure Portal Implementation
Test Sentiment & Opinion Mining and PII in **Language Studio**; test text safety thresholds in **Content Safety Studio / Microsoft Foundry**.

## 11. SDK/API Examples
`TextAnalyticsClient.analyze_sentiment(docs, show_opinion_mining=True)` and `ContentSafetyClient.analyze_text(AnalyzeTextOptions(text=...))`.

## 12. Security and Cost Considerations
- Always redact PII (`recognize_pii_entities`) *before* persisting analytics or sending text to non-PII-cleared dashboards.

## 13. Comparison with Related Technologies
| Need | Best Service |
|---|---|
| **Document/aspect sentiment + confidence scores** | Azure AI Language (`analyze_sentiment` + opinion mining) |
| **Nuanced tone (sarcasm, urgency, empathy)** | Foundry SLM/LLM JSON classification |
| **Harmful content & jailbreaks** | Azure AI Content Safety |
| **PII / PHI detection & redaction** | Azure AI Language (`recognize_pii_entities`) |

## 14. Common Mistakes
- Using basic positive/negative sentiment when you actually need **PII redaction** or **safety moderation** (different services!).

## 15. Troubleshooting
- **Missing healthcare IDs in PII detection:** Pass `domain_filter=PiiEntityDomain.PROTECTED_HEALTH_INFORMATION` (`phi`) to `recognize_pii_entities`.

## 16. Examination Preparation
- *"Identify which product feature customers like/dislike in reviews"* → **Azure AI Language Sentiment Analysis with Opinion Mining**.
- *"Detect & mask SSNs/medical IDs"* → **Azure AI Language PII detection**.

## 17. Practice Questions
### Beginner (5)
1. Which Azure AI Language feature links sentiment to specific aspects like "battery" or "screen"? A) Opinion mining B) Key vault C) Speech translation D) OCR
2. Which service detects Hate, Violence, Self-Harm, and Sexual content in text? A) Azure AI Content Safety B) Azure Translator C) Azure DNS D) Blob Storage
3. Which method detects and masks SSNs, emails, and credit cards? A) `recognize_pii_entities` B) `extract_key_phrases` C) `images.generate` D) `hybrid_search`
4. Which model is best for detecting subtle sarcasm or urgency? A) Foundry SLM/LLM with structured tone classification B) Regex only C) TTS D) DNS
5. What sentiment label does Azure AI Language return when a review has both positive and negative sentences? A) `mixed` B) `error` C) `429` D) `null`
### Intermediate (5)
6. A healthcare app must redact patient medical record numbers before analytics. Which parameter should you set on `recognize_pii_entities`? A) `domain_filter="phi"` B) `temperature=0` C) `detail="high"` D) `top_p=0.5`
7. Why run PII redaction *before* logging user prompts to a central analytics dashboard? A) Prevents sensitive customer data from leaking into logs/BI tools B) Reduces `max_tokens` C) Increases `temperature` D) Disables RBAC
8. When is Azure AI Language Sentiment cheaper/faster than prompting GPT-4o? A) High-volume standard polarity + aspect opinion mining B) Multi-step code generation C) Video editing D) Image inpainting
9. What does `ContentSafetyClient.analyze_text` return for each harm category? A) A severity score (e.g., 0, 2, 4, 6) so your app can apply custom thresholds B) Only a boolean C) Translated text D) Bounding boxes
10. An agent responds angrily to a rude customer. How do you enforce empathetic tone? A) System instructions + tone evaluation in CI/CD + output safety/tone check B) Set `temperature=2.0` C) Disable content filters D) Remove system prompt
### Advanced Scenario-Based (5)
11. A hotel chain analyzes 200,000 guest reviews/month to see how guests feel specifically about `"cleanliness"` vs. `"check-in"` vs. `"Wi-Fi"`. Which service & feature fits best? A) Azure AI Language `analyze_sentiment` with `show_opinion_mining=True` B) Content Safety `analyze_text` C) Azure Translator D) Document Intelligence
12. A financial chat app must block abusive messages, redact account numbers before storage, and route `"furious/escalation"` users to a senior human agent. Design the pipeline. A) Content Safety (`analyze_text` + Prompt Shields) → AI Language (`recognize_pii_entities` redaction) → SLM tone classifier (`enum` including `"furious"`) → Escalation router B) Single LLM prompt with no filters C) Speech SDK only D) Video analyzer
13. Your PII redactor misses a custom internal employee ID format `EMP-99812`. How do you close the gap? A) Combine Azure AI Language PII detection with a deterministic regex/custom recognizer for `EMP-\d{5}` B) Disable PII detection C) Raise `temperature` D) Switch to TTS
14. Users bypass a simple keyword profanity filter using leetspeak (`h4t3`). Why does Azure AI Content Safety catch it better? A) Uses ML-based semantic safety models rather than brittle exact-word lists alone B) Checks file size C) Uses `temperature=0` D) Uses BM25
15. You want to evaluate whether your support bot maintains a professional, empathetic tone across 500 test conversations. How? A) Run an LLM-as-a-Judge tone/coherence evaluator in `azure-ai-evaluation` against the golden conversation set B) Check HTTP 200 only C) Run OCR D) Check `pip list`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Sentiment Analysis & Opinion Mining — Azure AI Language](https://learn.microsoft.com/en-us/azure/ai-services/language-service/sentiment-opinion-mining/overview)
- [PII Detection — Azure AI Language](https://learn.microsoft.com/en-us/azure/ai-services/language-service/personally-identifiable-information/overview)

## 19. Revision Summary
- **Sentiment + Opinion Mining** = Azure AI Language; **Nuanced Tone** = Foundry SLM/LLM.
- **Safety** = Content Safety; **Sensitive Data (PII/PHI)** = `recognize_pii_entities`.
