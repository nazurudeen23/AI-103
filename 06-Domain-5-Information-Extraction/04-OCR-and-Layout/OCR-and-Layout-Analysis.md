# OCR, Layout Analysis, & Document Extraction (Objectives D5.2.01 – D5.2.07)

**Domain:** 5 — Implement information extraction solutions (10–15%)  
**Subdomain:** 5.2 Extract content from documents  
**Objectives Covered:** `D5.2.01`–`D5.2.07` (7 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Raw `pypdf` text extraction destroys multi-column layouts, tables, checkboxes, and scanned pages. Exam AI-103 tests **OCR**, **Layout Analysis**, **combining OCR + Layout**, **Field Extraction**, and generating **clean, grounded representations** using **Azure AI Document Intelligence** and **Azure Content Understanding**.

## 2. Learning Objectives
- Perform **multimodal document extraction**, **OCR**, and **layout analysis** (`D5.2.01`–`D5.2.03`).
- Combine **OCR and layout analysis** for **field extraction** and **structured document extraction** (`D5.2.04`–`D5.2.06`).
- Generate **clean, grounded representations** for downstream RAG and agents (`D5.2.07`).

## 3. Prerequisites
- [Multimodal Data Ingestion](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/01-Data-Ingestion/Multimodal-Data-Ingestion.md)

## 4. Detailed Conceptual Explanation
- **OCR (`prebuilt-read`):** Extracts printed/handwritten text, lines, words, and bounding polygons.
- **Layout Analysis (`prebuilt-layout`):** Adds structural semantics—**paragraphs, headings, reading order, tables (rows/columns/merged cells), selection marks (checkboxes), and Markdown output (`output_content_format="markdown"`)**!
- **Field Extraction:**
  - *Prebuilt Models:* `prebuilt-invoice`, `prebuilt-receipt`, `prebuilt-idDocument`, `prebuilt-tax.us.w2` (return typed key-value pairs with confidence scores + bounding regions).
  - *Custom Models:* Custom Template (fixed forms) vs. Custom Neural (varying layouts like contracts).

## 5. Technical Internals
```mermaid
flowchart LR
  PDF["Scanned / Complex PDF"] --> DI["Document Intelligence<br/>(prebuilt-layout / prebuilt-invoice)"]
  DI --> MD["Clean Markdown<br/>(Headings + Tables Preserved)"]
  DI --> JSON["Extracted Fields +<br/>Confidence + Bounding Regions"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Document Intelligence in Foundry Tools** (`azure-ai-documentintelligence`)
- **Azure Content Understanding** (Unified multimodal schema extraction)

## 8. Real-World Examples
- Converting 500-page financial 10-K PDFs with complex nested tables into clean Markdown via `prebuilt-layout` so RAG chunks preserve table columns accurately.

## 9. Python Implementation
See [Lab 10: Document Intelligence](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-10-Document-Intelligence/README.md) for executable layout/table validation and confidence-threshold routing.

## 10. Azure Portal Implementation
Use **Document Intelligence Studio** (`documentintelligence.ai.azure.com`) to visually inspect bounding boxes, tables, selection marks, and Markdown output.

## 11. SDK/API Examples
`DocumentIntelligenceClient.begin_analyze_document("prebuilt-layout", body=..., output_content_format=DocumentContentFormat.MARKDOWN)`.

## 12. Security and Cost Considerations
- Always inspect per-field `confidence` scores—route fields below threshold (e.g., `< 0.85`) to human review!

## 13. Comparison with Related Technologies
| Model | Best For |
|---|---|
| **`prebuilt-read`** | Raw OCR text extraction only |
| **`prebuilt-layout`** | Tables, headings, checkboxes, **Markdown for RAG** |
| **`prebuilt-invoice` / Custom** | Typed key-value field extraction with confidence scores |

## 14. Common Mistakes
- Using `prebuilt-read` for table-heavy PDFs instead of `prebuilt-layout` (loses table structure).
- Blindly accepting extracted fields with `confidence = 0.35` without human review.

## 15. Troubleshooting
- **Garbled multi-column reading order:** Switch from naive PDF text extraction to Document Intelligence `prebuilt-layout`.

## 16. Examination Preparation
- *"Preserve tables & headings from PDFs for RAG"* → **`prebuilt-layout` with Markdown output**.
- *"Extract typed fields from standard invoices with confidence scores"* → **`prebuilt-invoice`** (or Content Understanding).

## 17. Practice Questions
### Beginner (5)
1. Which Document Intelligence model extracts tables, headings, and selection marks? A) `prebuilt-layout` B) `prebuilt-read` only C) `gpt-image-1` D) `SpeechRecognizer`
2. Why output Markdown from `prebuilt-layout` for RAG? A) Preserves heading hierarchy and table structure for accurate chunking/LLM reasoning B) Compresses PDF to ZIP C) Disables RBAC D) Removes numbers
3. What should you check on every extracted invoice field before auto-posting to ERP? A) Field `confidence` score B) `temperature` C) `top_p` D) DNS TTL
4. Which Python SDK package connects to Document Intelligence? A) `azure-ai-documentintelligence` B) `azure-ai-vision` C) `flask` D) `numpy`
5. What does OCR extract from scanned images? A) Printed and handwritten text + bounding coordinates B) Audio waveforms C) Video MP4s D) SQL schemas
### Intermediate (5)
6. A custom form has fixed coordinates across all scans, whereas another contract set varies wildly in layout. Which custom Document Intelligence models fit each? A) Custom Template for fixed layout; Custom Neural for varying layouts B) Custom Template for both C) `prebuilt-read` only D) TTS
7. Why combine OCR and Layout analysis instead of OCR alone? A) OCR gives raw words; Layout groups them into reading order, tables, headers, and checkboxes B) OCR cannot read English C) Layout is free D) No difference
8. What does `DocumentContentFormat.MARKDOWN` return on `begin_analyze_document`? A) Clean Markdown representation of the entire document including Markdown tables B) Raw PNGs C) SQL inserts D) WAV audio
9. A field extracts `"$1,2OO.00"` (letter O instead of zero) with `confidence=0.61`. How should your pipeline handle it? A) Route to human-in-the-loop review due to low confidence + deterministic currency format validation B) Post `$0` to ERP C) Crash Python D) Increase `temperature`
10. When processing 5,000 scanned PDFs in Blob Storage, should you call `begin_analyze_document` synchronously in a web request? A) No—use async batch/queue workers because `begin_analyze_document` is a long-running operation B) Yes, 5,000 in one HTTP request C) Disable timeouts D) Use `recognize_once()`
### Advanced Scenario-Based (5)
11. An accounts-payable pipeline extracts `vendor`, `invoice_total`, and `line_items` from supplier PDFs. 90% are standard invoices, 10% are handwritten/unusual scans. Design the validation gate. A) Run `prebuilt-invoice` (or Content Understanding) → verify deterministic math (`sum(line_items) == invoice_total`) AND field `confidence >= 0.85` → auto-post if both pass, else route to human review B) Auto-post everything regardless of confidence C) Use `prebuilt-read` + regex only D) Raise `temperature`
12. Your RAG chatbot gives wrong answers on 3-column financial PDFs because `pypdf` reads across columns horizontally. Fix? A) Replace `pypdf` with Document Intelligence `prebuilt-layout` (`output_content_format="markdown"`) + layout-aware chunking B) Shrink chunk size to 10 words C) Set `temperature=0` D) Disable hybrid search
13. You need to extract `signature_present` (checkboxes) and `handwritten_notes` from insurance forms. Which Document Intelligence model supports selection marks + handwriting? A) `prebuilt-layout` (or Custom Neural) B) `extract_key_phrases` C) Azure Translator D) Speech SDK
14. A compliance auditor asks *where* on page 4 the extracted `total_amount` came from. What Document Intelligence metadata answers this? A) `bounding_regions` (page number + polygon coordinates) attached to the extracted field B) `temperature` C) `max_tokens` D) `top_p`
15. Document Intelligence returns `429` during a 10,000-PDF backfill. Fix? A) Pace worker concurrency with `asyncio.Semaphore`, respect `Retry-After`, or request higher S0 TPS quota B) Retry immediately in a tight loop C) Switch to Free F0 tier D) Disable RBAC

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Azure AI Document Intelligence Layout Model](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-layout)

## 19. Revision Summary
- **`prebuilt-layout` + Markdown** = best for RAG tables/headings/reading order.
- **Field Extraction:** Check **confidence scores + deterministic math/format checks + `bounding_regions`** provenance.
