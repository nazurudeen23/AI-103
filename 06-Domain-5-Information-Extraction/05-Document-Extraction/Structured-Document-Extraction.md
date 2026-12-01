# Structured Document Extraction for RAG & Agents (Objectives D5.2.05 – D5.2.07, D5.2.09, D5.2.10, D5.2.14)

**Domain:** 5 — Implement information extraction solutions (10–15%)  
**Subdomain:** 5.2 Extract content from documents  
**Objectives Covered:** `D5.2.05`, `D5.2.06`, `D5.2.07`, `D5.2.09`, `D5.2.10`, `D5.2.14` (6 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Extracting text is only step one; turning messy documents into **agent-compatible** (clean JSON schemas) and **RAG-compatible** (section-scoped Markdown + metadata) representations enables accurate **downstream reasoning** without hallucination.

## 2. Learning Objectives
- Perform **structured document extraction** (`D5.2.06`) and generate **clean, grounded representations** (`D5.2.07`).
- Produce **agent-compatible** (`D5.2.09`) and **RAG-compatible** (`D5.2.10`) document representations.
- Perform **downstream reasoning** using extracted document information (`D5.2.14`).

## 3. Prerequisites
- [OCR & Layout Analysis](file:///d:/research/AI-103/06-Domain-5-Information-Extraction/04-OCR-and-Layout/OCR-and-Layout-Analysis.md)

## 4. Detailed Conceptual Explanation
- **RAG-Compatible Representation (`D5.2.10`):** Clean Markdown split at heading boundaries (`#`, `##`), preserving full Markdown tables intact, enriched with `doc_id`, `section_title`, `page_number`, and `allowed_groups`.
- **Agent-Compatible Representation (`D5.2.09`):** Compact, typed JSON objects (omitting noisy layout coordinates unless needed for audit) so an agent's context window isn't wasted on 50KB of raw bounding-box JSON!
- **Downstream Reasoning (`D5.2.14`):** Feeding clean extracted JSON/Markdown into a reasoning LLM or deterministic rules engine (e.g., comparing extracted contract clauses against corporate policy).

## 5. Technical Internals
```mermaid
flowchart LR
  Raw["Raw PDF / Scan"] --> Ext["OCR + Layout + Schema Extraction"]
  Ext --> RAG["RAG Format:<br/>Heading-Chunked Markdown + Metadata"]
  Ext --> Agent["Agent Format:<br/>Compact Typed JSON"]
  Agent --> Reason["Downstream Reasoning / Rules Engine"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure Content Understanding** & **Azure AI Document Intelligence**
- **Azure AI Search** & **Microsoft Foundry Agents**

## 8. Real-World Examples
- **Contract Review Agent:** Document extraction outputs compact JSON (`parties`, `indemnity_cap`, `governing_law`) for the agent's rules engine *and* Markdown chunks for semantic Q&A.

## 9. Python Implementation
See [Lab 10](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-10-Document-Intelligence/README.md) and [Lab 11](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-11-Content-Understanding/README.md).

## 10. Azure Portal Implementation
Inspect Markdown vs. structured JSON outputs in **Content Understanding** or **Document Intelligence Studio**.

## 11. SDK/API Examples
Split Markdown by headings (`re.split(r"(?m)^#{1,3} ", md)`) while keeping `| col |` tables together in one chunk.

## 12. Security and Cost Considerations
- Stripping verbose polygon coordinates from agent tool responses can cut agent input tokens by 70–90%!

## 13. Comparison with Related Technologies
| Target Consumer | Optimal Representation |
|---|---|
| **RAG Index (AI Search)** | Heading-aware Markdown chunks + metadata/ACLs |
| **AI Agent / Rules Engine** | Compact typed JSON (with optional `doc_id`/`page` provenance) |

## 14. Common Mistakes
- Returning raw 100KB Document Intelligence JSON (every word's bounding box) directly into an AI agent's tool output!

## 15. Troubleshooting
- **Agent hits context limit after calling document tool:** Project only the extracted `fields` + `markdown` summary, excluding word-level bounding polygons.

## 16. Examination Preparation
- *"Prepare documents for RAG"* → **Heading-preserving Markdown chunks**.
- *"Prepare documents for Agent tool consumption"* → **Compact structured JSON** (no raw word-level coordinate bloat).

## 17. Practice Questions
### Beginner (5)
1. Why strip word-level bounding-box polygons before returning extracted data to an AI agent? A) Avoids blowing up the agent's context window and token cost B) Agents cannot read JSON C) Increases accuracy D) Disables RBAC
2. What format is ideal for RAG chunking of complex documents? A) Clean Markdown preserving headings and tables B) Unformatted single-line string C) Raw binary D) WAV
3. What enables downstream reasoning over extracted documents? A) Clean typed JSON fields + grounded Markdown context B) Random sampling C) `temperature=2` D) Disabling schemas
4. Why split Markdown by headings instead of fixed 500-character cuts? A) Keeps semantically related paragraphs and tables together B) Uses 0 tokens C) Disables vectors D) Skips indexing
5. Where should page numbers and source URIs be stored? A) As chunk/record metadata for citations and auditability B) Deleted C) In `temperature` D) In `.env`
### Intermediate (5)
6. A table with 20 rows is split across 3 chunks by a naive token splitter, losing column headers on chunks 2 and 3. Fix? A) Use table-aware chunking that keeps small tables whole or repeats the Markdown table header row on each split chunk B) Lower `max_tokens` C) Set `temperature=0` D) Remove tables
7. An agent calls `extract_contract` and receives 90,000 tokens of raw OCR JSON, causing `429` errors. Fix? A) Transform the raw API response inside the tool wrapper into compact JSON (`fields` + `summary_markdown`) before returning to the agent B) Increase `max_tokens` C) Disable the tool D) Raise `temperature`
8. How do you preserve audit provenance while keeping agent payloads compact? A) Store full bounding polygons in Blob/DB keyed by `extraction_id` and pass only `extraction_id` + `page` + `fields` to the agent B) Pass everything in prompt C) Delete bounding boxes D) Disable logging
9. Which downstream component should check whether `contract_value > $1,000,000`? A) Deterministic Python/rules engine operating on the extracted JSON B) Creative LLM prose C) Image model D) Translator
10. What makes a representation "grounded"? A) Every extracted value traces back to a verifiable source span/page in the original document B) It uses `temperature=1.5` C) It has no citations D) It is fine-tuned
### Advanced Scenario-Based (5)
11. You are building an enterprise Legal Agent that both answers questions over 500-page merger agreements and checks 12 compliance clauses. How should you represent the extracted documents? A) Produce dual representations: heading/table-aware Markdown chunks indexed in AI Search for RAG + compact typed JSON clause schema for deterministic compliance checks & agent reasoning B) Store raw OCR word polygons in the agent thread C) Use plain `pypdf` text D) Paste 500 pages into system prompt
12. Downstream reasoning fails because a PDF table's merged header cells were flattened into unreadable text. Fix? A) Use Document Intelligence `prebuilt-layout` or Content Understanding Markdown output, which preserves Markdown/HTML table structure B) Use `prebuilt-read` C) Increase `temperature` D) Switch to TTS
13. An agent needs to compare 5 vendor quotes side-by-side. Passing 5 full Markdown PDFs exceeds context limits. Best pattern? A) Extract each quote into a uniform compact JSON schema first, then pass the 5 compact JSON objects to the reasoning agent B) Concatenate all 5 raw PDFs C) Drop 4 quotes D) Increase `top_p`
14. Your RAG chunks include repetitive page headers/footers ("Confidential - Page 12 of 80") that pollute embeddings. Fix? A) Strip header/footer/pageNumber roles during layout post-processing before chunking/embedding B) Keep them in every chunk C) Set `temperature=0` D) Disable Semantic Ranker
15. How do you validate that structured extraction didn't drop critical table rows before downstream reasoning? A) Run deterministic completeness checks (e.g., row counts, subtotal reconciliation) and flag mismatches for human review B) Trust 100% blindly C) Check HTTP 200 only D) Use Fluency evaluator

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Document Intelligence Markdown & Layout](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-layout)

## 19. Revision Summary
- **RAG:** Heading/table-aware Markdown (strip noisy headers/footers) + metadata.
- **Agents:** Compact typed JSON (strip word-level polygons; store full provenance externally).
