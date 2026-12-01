# Azure Content Understanding: Analyzers & Markdown/JSON Outputs (Objectives D5.2.08 – D5.2.14)

**Domain:** 5 — Implement information extraction solutions (10–15%)  
**Subdomain:** 5.2 Extract content from documents  
**Objectives Covered:** `D5.2.08`, `D5.2.09`, `D5.2.10`, `D5.2.11`, `D5.2.12`, `D5.2.13`, `D5.2.14` (7 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
**Azure Content Understanding** unifies document, image, audio, and video extraction in **Microsoft Foundry Tools**. For documents (`D5.2.08`–`D5.2.14`), you configure **Analyzers** with custom schemas to simultaneously produce **Markdown representations** (for RAG) and **structured JSON fields** (for agents and downstream reasoning).

## 2. Learning Objectives
- Use **Azure Content Understanding** for documents (`D5.2.08`).
- Configure **Content Understanding analyzers** (`D5.2.11`).
- Generate **structured JSON** (`D5.2.12`) and **Markdown output** (`D5.2.13`) compatible with RAG and agents (`D5.2.09`, `D5.2.10`, `D5.2.14`).

## 3. Prerequisites
- [Structured Document Extraction](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/05-Document-Extraction/Structured-Document-Extraction.md)
- [Content Understanding for Vision](file:///d:/research/AI-103/04-Domain-3-Computer-Vision/05-Content-Understanding/Content-Understanding-Vision.md)

## 4. Detailed Conceptual Explanation
- **Analyzer Configuration (`D5.2.11`):**
  - `baseAnalyzerId` (e.g., `prebuilt-documentAnalyzer`), `fieldSchema` (custom fields with `type`, `method`: `extract`/`generate`/`classify`, `description`), and `config` (`returnDetails`, `enableOcr`, `enableLayout`).
- **Dual Outputs (`D5.2.12`, `D5.2.13`):**
  - `contents[].markdown`: Clean Markdown with tables and headings ready for RAG chunking.
  - `contents[].fields`: Typed JSON (`valueString`, `valueNumber`, `valueDate`, `valueArray`) with `confidence` and `source` grounding spans!
- **Document Intelligence vs. Content Understanding:**
  - *Document Intelligence:* Specialized for pure document OCR, dense layout, and prebuilt tax/ID/invoice models.
  - *Content Understanding:* Best when you want **custom zero-shot/schema-driven extraction** (`generate`/`classify`/`extract`) across **documents, images, audio, and video** in one unified Foundry API.

## 5. Technical Internals
```mermaid
flowchart LR
  Doc["PDF / Image / Audio / Video"] --> An["Content Understanding Analyzer<br/>(fieldSchema + config)"]
  An --> MD["contents[].markdown<br/>(RAG-Compatible)"]
  An --> Fields["contents[].fields<br/>(Agent-Compatible JSON + Confidence)"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure Content Understanding in Microsoft Foundry Tools**

## 8. Real-World Examples
- Configuring a `lease-analyzer` that extracts `monthly_rent`, `renewal_notice_days`, and `early_termination_summary` (`method="generate"`) alongside full Markdown.

## 9. Python Implementation
See [Lab 11: Content Understanding](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-11-Content-Understanding/README.md) for executable analyzer schema validation and Markdown/JSON dual-output routing.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Content Understanding** → **Create analyzer**: define fields (`extract`, `generate`, `classify`), upload sample PDFs, and inspect both JSON fields and Markdown preview.

## 11. SDK/API Examples
`PUT /contentunderstanding/analyzers/{id}?api-version=...` → `POST /contentunderstanding/analyzers/{id}:analyze` → poll `GET /contentunderstanding/analyzerResults/{opId}`.

## 12. Security and Cost Considerations
- Content Understanding inherits Foundry's Entra ID auth, Private Endpoints, and safety guardrails; use `extract` where verbatim text suffices and `generate` only when synthesis is required.

## 13. Comparison with Related Technologies
| Feature | Document Intelligence | Content Understanding |
|---|---|---|
| **Modalities** | Documents / Images | **Documents, Images, Audio, Video** |
| **Custom Schema without Training** | Limited (needs labeled training for custom) | **Built-in (`extract`, `generate`, `classify`)** |
| **Prebuilt Tax/ID/W2 Models** | **Extensive** | General + custom schemas |

## 14. Common Mistakes
- Using `method="generate"` when you want exact verbatim `method="extract"` (risks paraphrasing exact IDs).

## 15. Troubleshooting
- **Missing field values:** Refine field `description` and test against 5–10 representative documents in Foundry Studio.

## 16. Examination Preparation
- *"Zero-shot custom schema extraction + classification across PDFs, audio, and video without training data"* → **Azure Content Understanding**.
- *"Prebuilt W-2 / US Driver License / specialized dense OCR"* → **Azure AI Document Intelligence**.

## 17. Practice Questions
### Beginner (5)
1. What two primary outputs does a Content Understanding document analyzer produce? A) Clean Markdown (`markdown`) and structured JSON (`fields`) B) MP3 and PNG C) SQL and CSS D) Only raw pixels
2. Which field `method` extracts verbatim values vs. synthesizing summaries? A) `extract` vs. `generate` B) `delete` vs. `drop` C) `ping` vs. `curl` D) `read` vs. `write`
3. Does Content Understanding require hundreds of labeled training files for a custom schema? A) No—custom schemas work zero-shot via field definitions and descriptions B) Yes, minimum 10,000 C) Yes, PyTorch required D) Only for audio
4. Which Foundry Tool supports documents, images, audio, AND video in one unified analyzer model? A) Azure Content Understanding B) Azure Translator C) Azure DNS D) Key Vault
5. How is `:analyze` executed in Content Understanding? A) Asynchronous request + polling operation URL B) Synchronous 1ms GET C) FTP D) SMTP
### Intermediate (5)
6. When should you still choose Azure AI Document Intelligence over Content Understanding? A) When you need specialized prebuilt models (e.g., W-2, ID documents, health insurance cards) or pure high-speed OCR/layout B) For video segmentation C) For MP3 audio D) Never
7. How do you classify documents into 50 categories without training a custom classifier? A) Use Content Understanding classifier/schema (`classify`) with category names and descriptions B) Train a 70B LLM from scratch C) Use `temperature=2` D) Use TTS
8. Why does Content Understanding return `source` spans and `confidence` on extracted fields? A) Enables grounding verification and routing low-confidence fields to human review B) Wastes bandwidth C) Disables RBAC D) Increases `max_tokens`
9. How do you feed Content Understanding output into BOTH a RAG index and an AI Agent? A) Index `markdown` chunks into Azure AI Search for RAG, and expose `fields` JSON as a compact tool output for the Agent B) Paste raw PDFs into chat C) Discard `markdown` D) Discard `fields`
10. What happens if a Content Understanding analyzer encounters unsafe content? A) Platform safety guardrails flag/surface safety warnings or errors in the response B) It disables Entra ID C) It deletes the Storage account D) Nothing
### Advanced Scenario-Based (5)
11. An insurance company wants to extract `policy_id` (verbatim), `incident_summary` (2-sentence synthesis), and `claim_category` (1 of 12 types) from mixed PDFs and recorded phone calls with zero labeled training data. Best service? A) Azure Content Understanding with custom `fieldSchema` using `extract`, `generate`, and `classify` methods B) Document Intelligence `prebuilt-read` + manual regex C) Azure Translator D) Image generation
12. Your analyzer extracts `effective_date` as `"next Tuesday"` instead of ISO `YYYY-MM-DD`. Fix? A) Set field `type: "date"` and specify `"ISO 8601 YYYY-MM-DD format"` in the field `description` B) Set `temperature=1.8` C) Remove the field D) Switch to `prebuilt-read`
13. An enterprise already has 5,000 labeled W-2 tax forms and needs ultra-fast prebuilt tax field extraction. Best choice? A) Azure AI Document Intelligence (`prebuilt-tax.us.w2`) B) Video analyzer C) Speech SDK D) Custom LLM prompt from scratch
14. A Content Understanding pipeline feeds an autonomous financial agent. One extracted `total` has `confidence = 0.52`. What should happen? A) Downstream validation routes `confidence < 0.85` to a Human-in-the-Loop review queue rather than auto-approving B) Auto-approve anyway C) Round up by 10% D) Disable confidence scores
15. How do you version and promote Content Understanding analyzer schemas across Dev, Staging, and Prod? A) Store analyzer JSON definitions in Git and deploy/update via CI/CD scripts against Dev → Staging → Prod Foundry endpoints using OIDC auth B) Edit Prod manually in browser C) Copy-paste in Slack D) Hardcode in `.env`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Azure Content Understanding Document Solutions](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/document/overview)

## 19. Revision Summary
- **Content Understanding** = unified multimodal analyzers (`extract`, `generate`, `classify`) outputting **Markdown (RAG)** + **JSON fields (Agents)** with confidence/grounding.
