# Language-Model Text Analysis, Summarization, & Customization (Objectives D4.1.03 – D4.1.06, D4.1.14 – D4.1.16)

**Domain:** 4 — Implement text analysis solutions (10–15%)  
**Subdomain:** 4.1 Apply language-model text analysis  
**Objectives Covered:** `D4.1.03`, `D4.1.04`, `D4.1.05`, `D4.1.06`, `D4.1.14`, `D4.1.15`, `D4.1.16` (7 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Domain 4 focuses on extracting meaning from text and audio using **Foundry LLMs/SLMs** and **Foundry Tools (Azure AI Language)**. You must know when to use **prompt-based extraction + structured JSON**, **compliance summarization**, and **domain-specific customization** vs. prebuilt Azure AI Language endpoints.

## 2. Learning Objectives
- Perform **text summarization**, **compliance summarization**, and **prompt-based extraction** (`D4.1.03`, `D4.1.05`, `D4.1.15`).
- Generate **structured JSON output** (`D4.1.04`) and use **Foundry Tools for text analysis** (`D4.1.06`).
- Apply **domain-specific language-model customization** and **domain-specific information extraction** (`D4.1.14`, `D4.1.16`).

## 3. Prerequisites
- [Generative AI Engineering](file:///d:/research/AI-103/01-Foundations/Generative-AI/Generative-AI-Engineering.md)

## 4. Detailed Conceptual Explanation
- **Prompt-Based Extraction + Structured JSON (`D4.1.04`, `D4.1.05`):** Define a Pydantic/JSON Schema and set `temperature=0.0` so messy emails, transcripts, or clinical notes become strict JSON records.
- **Compliance Summarization (`D4.1.15`):** Summarizing contracts, audit logs, or regulatory filings with **extractive/grounded constraints** (preserving exact dates, dollar figures, obligations, and citations without paraphrasing away legal meaning).
- **Domain-Specific Customization (`D4.1.14`, `D4.1.16`):**
  - *Few-shot prompting + glossary:* First choice for domain jargon.
  - *Azure AI Language Custom NER / Custom Text Classification:* Deterministic, low-cost when you have labeled domain data.
  - *Fine-tuning an LLM/SLM:* When domain taxonomy/formatting is too complex for prompts alone.

## 5. Technical Internals
```mermaid
flowchart LR
  Text["Unstructured Text /<br/>Compliance Filing"] --> Choice{"Task Type?"}
  Choice -->|Standard PII / Key Phrases / Extractive Summary| AILang["Azure AI Language<br/>(Fast, Deterministic)"]
  Choice -->|Custom Schema / Reasoning / Compliance Synthesis| LLM["Foundry LLM / SLM<br/>(JSON Schema + temp=0.0)"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry** (LLMs, SLMs, Fine-Tuning)
- **Azure AI Language in Foundry Tools** (Summarization, Custom NER, Custom Classification)

## 8. Real-World Examples
- **Compliance Summarization:** Summarizing 50-page GDPR vendor DPAs into `{ "subprocessors": [...], "breach_window_hours": int, "retention_days": int }`.

## 9. Python Implementation
See [Lab 09: Text & Speech](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-09-Text-and-Speech/README.md) for executable JSON text extraction and compliance summarization validation.

## 10. Azure Portal Implementation
Use **Language Studio / Microsoft Foundry** to test prebuilt summarization vs. custom JSON extraction prompts.

## 11. SDK/API Examples
`openai_client.chat.completions.create(..., response_format={"type": "json_schema", ...})` or `TextAnalyticsClient` (`azure-ai-textanalytics`).

## 12. Security and Cost Considerations
- Use **Azure AI Language** or **SLMs** for high-volume deterministic extraction; reserve frontier LLMs for complex compliance reasoning.

## 13. Comparison with Related Technologies
| Approach | Best For |
|---|---|
| **Foundry LLM + JSON Schema** | Complex/nested schemas, zero-shot custom fields, compliance synthesis |
| **Azure AI Language** | Fast, predictable, low-cost PII redaction, sentiment, standard NER |

## 14. Common Mistakes
- Using abstractive summarization without grounding checks on legal/compliance documents (risks altering numeric obligations).

## 15. Troubleshooting
- **Long document exceeds context window:** Use **Map-Reduce** (summarize chunks into structured JSON, then synthesize final compliance summary).

## 16. Examination Preparation
- *"Extract custom nested JSON from unstructured clinical/legal text with zero training data"* → **Foundry LLM with JSON Schema (`temperature=0.0`)**.

## 17. Practice Questions
### Beginner (5)
1. Which response format guarantees valid JSON output matching your fields? A) JSON Schema structured output B) Free-text Markdown C) CSV D) WAV
2. Which temperature suits compliance summarization? A) `0.0` B) `1.5` C) `2.0` D) `0.9`
3. Which Foundry Tool provides prebuilt PII, sentiment, and key-phrase extraction without prompting? A) Azure AI Language B) Azure Bastion C) Azure DNS D) Key Vault
4. What is domain-specific customization? A) Adapting a model/pipeline to industry jargon, schemas, or rules via few-shot, custom NER, or fine-tuning B) Changing font size C) Deleting RBAC D) Disabling logs
5. How do you summarize a 300-page regulatory PDF that exceeds a model's context window? A) Chunk and run Map-Reduce summarization B) Truncate the last 280 pages C) Set `temperature=2` D) Use TTS
### Intermediate (5)
6. Why is Map-Reduce preferred over truncation for compliance summarization? A) Truncation silently drops obligations on later pages; Map-Reduce covers the entire document B) Truncation is 100% accurate C) Map-Reduce uses 0 tokens D) Truncation is required by HIPAA
7. When should you prefer fine-tuning over few-shot prompting for domain extraction? A) When you have hundreds/thousands of labeled examples and a complex taxonomy that bloats prompt tokens B) When data changes hourly C) When you have 0 examples D) Never
8. What is the difference between extractive and abstractive summarization? A) Extractive selects verbatim key sentences; abstractive synthesizes new phrasing B) No difference C) Extractive uses images D) Abstractive is always shorter
9. How do you prevent a compliance summarizer from altering dollar figures or SLA hours? A) Instruct verbatim preservation of numbers/dates + `temperature=0.0` + post-check numbers against source text B) Set `temperature=1.2` C) Remove context D) Use `top_p=0.9`
10. Which option is most cost-effective for extracting 3 fixed fields from 500k short emails/day? A) Fine-tuned or few-shot SLM (`gpt-4o-mini` / Phi-4) with JSON Schema B) Largest reasoning LLM C) Video model D) Manual entry
### Advanced Scenario-Based (5)
11. A healthcare insurer needs to extract `diagnosis_codes`, `denial_reason`, and `appeal_deadline` from 20-page appeal letters into a strict ERP schema. Best approach? A) Extract clean Markdown/text → Foundry LLM/SLM with strict JSON Schema (`temperature=0.0`) + few-shot medical examples + deterministic date/code validator B) Unconstrained chat prompt C) Speech-to-Text D) Image generation
12. A legal team finds that abstractive summaries occasionally soften `"shall not"` to `"may avoid"`. How do you fix this? A) Use extractive/citation-grounded summarization requiring verbatim clause quotes alongside summaries + groundedness evaluation B) Increase `temperature` C) Switch to TTS D) Remove system prompt
13. You have 5,000 labeled biotech abstracts and need custom entity extraction at < 20ms latency. Which two options fit? A) Azure AI Language Custom NER or a distilled/fine-tuned SLM B) Frontier reasoning LLM with 50-page prompt C) Video analyzer D) Translator
14. Your JSON extraction pipeline fails when an optional field (`middle_name`) is missing in source text because the model invents `"N/A"`. Fix? A) Make `middle_name` nullable (`["string", "null"]`) in the JSON Schema and instruct `"Return null if not explicitly present"` B) Set `temperature=1.0` C) Remove schema D) Crash on null
15. How do you evaluate a domain-specific summarization model before production? A) Automated Groundedness + Relevance + domain-rubric evaluation on a golden human-reviewed dataset B) Check HTTP 200 only C) Count words D) Check `.env`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Azure AI Language Overview](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)
- [Structured Outputs in Foundry Models](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/structured-outputs)

## 19. Revision Summary
- **JSON Schema + `temperature=0.0`** = reliable structured extraction.
- **Compliance Summarization:** Preserve exact numbers/dates, use Map-Reduce for long docs, verify groundedness.
