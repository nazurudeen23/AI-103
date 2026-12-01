# Named Entity & Topic Extraction (Objectives D4.1.01, D4.1.02)

**Domain:** 4 — Implement text analysis solutions (10–15%)  
**Subdomain:** 4.1 Apply language-model text analysis  
**Objectives Covered:** `D4.1.01`, `D4.1.02` (2 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
**Named Entity Recognition/Extraction (NER)** identifies structured entities (People, Organizations, Locations, Dates, Order IDs, Medical Codes), while **Topic Extraction** (Key Phrase Extraction / Theme Clustering) identifies what a document or conversation is about.

## 2. Learning Objectives
- Perform **named entity extraction** (`D4.1.01`) using both Azure AI Language and Foundry LLMs.
- Perform **topic extraction** (`D4.1.02`) for routing, analytics, and metadata tagging.

## 3. Prerequisites
- [Language-Model Text Analysis](file:///d:/research/AI-103/05-Domain-4-Text-Analysis/01-Text-Analysis/Language-Model-Text-Analysis.md)

## 4. Detailed Conceptual Explanation
- **Prebuilt NER (Azure AI Language):** Fast, deterministic extraction of standard entities (`Person`, `Organization`, `DateTime`, `Quantity`, `URL`, `Email`) with character offsets and confidence scores.
- **Custom / LLM NER:** Use **Custom NER** (when you have labeled domain data) or **LLM JSON Schema extraction** (zero-shot/few-shot for bespoke entities like `policy_number`, `part_sku`).
- **Topic Extraction:** Use **Key Phrase Extraction** (Azure AI Language) for fast noun-phrase tags, or **LLM Structured Topic Classification** (`enum` of business topics + emerging theme summary) for call-center and feedback analytics.

## 5. Technical Internals
```mermaid
flowchart LR
  Doc["Support Transcript / Article"] --> Choice{"Standard Entities or<br/>Custom Taxonomy?"}
  Choice -->|Standard NER / Key Phrases| Lang["Azure AI Language<br/>(recognize_entities / extract_key_phrases)"]
  Choice -->|Custom Domain Entities / Topics| LLM["Foundry SLM/LLM<br/>(JSON Schema + Enum)"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Language** (`recognize_entities`, `extract_key_phrases`, Custom NER)
- **Microsoft Foundry Models** (LLM/SLM structured extraction)

## 8. Real-World Examples
- Tagging 10,000 daily call transcripts with `topics: ["billing_dispute", "outage"]` and extracting `account_id` + `product_sku` as search index metadata.

## 9. Python Implementation
See [Lab 09: Text & Speech](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-09-Text-and-Speech/README.md).

## 10. Azure Portal Implementation
Test prebuilt NER and Key Phrase Extraction in **Azure Language Studio** (`language.cognitive.azure.com`) or Foundry.

## 11. SDK/API Examples
`TextAnalyticsClient.recognize_entities(documents)` and `TextAnalyticsClient.extract_key_phrases(documents)`.

## 12. Security and Cost Considerations
- Combine **Azure AI Language PII Detection** (`recognize_pii_entities`) to redact sensitive entities *before* sending text to downstream analytics or logs.

## 13. Comparison with Related Technologies
| Capability | Azure AI Language | Foundry LLM/SLM |
|---|---|---|
| **Standard NER & Offsets** | Built-in, fast, cheap | Needs prompting |
| **Zero-shot Custom Entities** | Requires training Custom NER | **Immediate via JSON Schema** |

## 14. Common Mistakes
- Using a frontier LLM just to extract standard dates/emails/key phrases when Azure AI Language or an SLM is cheaper and faster.

## 15. Troubleshooting
- **Inconsistent topic names from LLM:** Constrain topics using a JSON Schema `enum` list.

## 16. Examination Preparation
- *"Extract custom domain entities with zero labeled training data"* → **Foundry LLM/SLM with JSON Schema**.
- *"Extract standard entities with exact character offsets at low cost"* → **Azure AI Language NER**.

## 17. Practice Questions
### Beginner (5)
1. What does NER extract? A) Named entities like people, organizations, dates, and quantities B) Video frames C) Audio bitrates D) DNS zones
2. Which Azure AI Language method extracts main talking points/noun phrases? A) `extract_key_phrases` B) `generate_image` C) `translate_speech` D) `create_index`
3. How do you keep LLM-extracted topics consistent across 10,000 tickets? A) Constrain `topic` to an `enum` in JSON Schema B) Set `temperature=1.8` C) Remove system prompt D) Use TTS
4. Which service provides exact character offset (`offset`, `length`) for entities out of the box? A) Azure AI Language NER B) Video generation C) Image inpainting D) Key Vault
5. What is a common use of extracted entities/topics in RAG? A) Populating Azure AI Search filterable metadata fields B) Disabling vector search C) Increasing `max_tokens` D) Replacing Entra ID
### Intermediate (5)
6. You need to extract `warranty_id` and `defect_component` from repair notes with zero training data. Best choice? A) Foundry SLM/LLM with JSON Schema + few-shot examples B) Prebuilt Key Phrases only C) Translator D) Speech SDK
7. Why redact PII entities (`recognize_pii_entities`) before logging support transcripts? A) Protect customer privacy and comply with GDPR/HIPAA B) Reduce `temperature` C) Speed up `pip` D) Enable PTU
8. What is the difference between Prebuilt NER and Custom NER in Azure AI Language? A) Prebuilt handles generic entities; Custom NER is trained on labeled data for domain-specific entities B) No difference C) Custom NER is only for audio D) Prebuilt requires GPU training
9. A topic-extraction prompt returns `"Billing Issue"`, `"billing"`, and `"Invoices"` for the same theme. Fix? A) Define a canonical `enum` taxonomy in the JSON Schema B) Raise `temperature` C) Remove JSON D) Use `top_p=0.9`
10. Which approach is best for high-volume standard entity extraction (Person, Org, Date) with strict latency? A) Azure AI Language `recognize_entities` B) Frontier reasoning LLM C) Video analyzer D) Image gen
### Advanced Scenario-Based (5)
11. A media archive indexes 100,000 news articles into Azure AI Search and wants facet filters for `Person`, `Organization`, and `Topic`. Design the pipeline. A) Attach Azure AI Language NER + Key Phrase / LLM topic enrichment skills to the AI Search Indexer skillset, mapping outputs to filterable/facetable index fields B) Paste all articles into chat C) Use Speech-to-Text D) Disable indexing
12. A legal firm must detect and mask `SSN`, `CreditCard`, and `Person` names *before* sending contracts to an external LLM. What should you run first? A) Azure AI Language `recognize_pii_entities` (redaction) in-region before LLM inference B) Send raw contracts to LLM and ask it to ignore SSNs C) Set `temperature=0` D) Use `detail="low"`
13. Your LLM topic extractor assigns only 1 topic per email, missing multi-issue emails ("billing + login bug"). Fix? A) Change schema to `"topics": {"type": "array", "items": {"enum": [...]}}` B) Lower `max_tokens` C) Increase `temperature` D) Use binary classification
14. Custom NER accuracy on a rare medical code is 72% due to only 15 labeled examples. What alternative improves accuracy without 1,000 labels? A) Few-shot SLM/LLM with JSON Schema and clear code definitions B) Delete the schema C) Use Key Phrases D) Increase `temperature`
15. How do you evaluate NER extraction quality objectively? A) Compute Precision, Recall, and F1-score against a human-annotated golden test set B) Check HTTP 200 only C) Measure word count D) Use Fluency score

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Named Entity Recognition — Azure AI Language](https://learn.microsoft.com/en-us/azure/ai-services/language-service/named-entity-recognition/overview)

## 19. Revision Summary
- **Prebuilt NER / Key Phrases / PII** → Azure AI Language.
- **Zero-shot custom entities / canonical topics** → Foundry SLM/LLM + JSON Schema `enum`.
