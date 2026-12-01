# AI-103 Mock Exam 03 (Timed Practice)

**Questions:** 25 (Weighted across Domains 1–5) | **Suggested Time:** 45 minutes | **Internal Target:** ≥ 85% (22/25)  
*Do not open [Mock-Exam-03-Answer-Key.md](file:///d:/research/AI-103/09-Exam-Preparation/Mock-Exam-03/Mock-Exam-03-Answer-Key.md) until you submit your answers.*

1. One Foundry Resource with 3 isolated team workspaces (HR, Finance, Support). Best structure? A) 1 Foundry Resource + 3 Foundry Projects B) 3 Subscriptions C) 1 shared project D) Local `.venv`
2. A Managed Compute fine-tuned Llama endpoint costs money over the weekend with 0 traffic. Why? A) Managed Compute bills 24/7 for underlying GPU VM uptime B) Serverless bills when idle C) Key Vault charges hourly D) RBAC fee
3. How do you ensure an AI Search Indexer reads from a Storage account with Public Access disabled? A) Search Managed Identity (`Storage Blob Data Reader`) + Shared Private Link / Trusted Services B) Public anonymous container C) API key in `.env` D) Disable HTTPS
4. What does `Annotate Only` do on a content filter? A) Logs/flags triggers without blocking delivery B) Disables logging C) Blocks all traffic D) Increases `temperature`
5. Which evaluation runs on PRs vs. pre-Prod release to balance speed and cost? A) Fast unit tests + small smoke eval on PR; full golden eval suite nightly/pre-Prod B) Full 10,000-case eval on every typo C) No evals D) Test in Prod only
6. Which prompt technique stabilizes JSON output formatting alongside JSON Schema? A) Few-shot examples + `temperature=0.0` B) `temperature=1.8` C) Removing system prompt D) `presence_penalty=2.0`
7. Why use `asyncio.gather()` when an LLM emits 3 independent tool calls in one turn? A) Executes tools concurrently, cutting total latency B) Triples cost C) Disables RBAC D) Breaks JSON
8. Two specialist agents (Legal, Finance) ping-pong infinitely. Fix? A) Supervisor orchestrator + `max_handoffs` limit B) Add a 3rd agent C) Raise `temperature` D) Remove schemas
9. Which agent failure occurs when `thread_id` is not verified against `user_id`? A) Cross-user conversation data leakage (IDOR) B) `429` throttling C) Model drift D) OCR failure
10. What does `finish_reason="content_filter"` mean? A) Output was blocked/truncated by a safety filter B) `max_tokens` reached C) Tool call emitted D) Success
11. How do you compare before/after inspection photos in one multimodal call? A) Pass two `image_url` items in the `messages` content list B) Concatenate base64 strings C) Use Speech SDK D) Use Translator
12. Which mechanism proves AI origin on generated marketing images? A) C2PA Content Credentials / watermarking B) JPEG compression C) `temperature=0` D) BM25
13. You need to preserve `<a>` HTML tags during Azure Translator calls. Parameter? A) `text_type="html"` B) `temperature=0` C) `detail="low"` D) `top_p=0.5`
14. Which Speech mode transcribes 5,000 archived 1-hour WAV files in Blob Storage? A) Batch Transcription API B) `recognize_once()` C) TTS D) `TranslationRecognizer`
15. How do you summarize a 200-page compliance PDF exceeding the context window without losing obligations? A) Map-Reduce chunk summarization + citation grounding B) Truncate after page 10 C) Set `temperature=1.5` D) Use TTS
16. Which Azure AI Language method masks SSNs and emails? A) `recognize_pii_entities` B) `extract_key_phrases` C) `analyze_sentiment` D) `images.edit`
17. After deleting blobs from Storage, deleted docs still appear in RAG. Why? A) Missing deletion-detection / soft-delete policy on the AI Search data source B) `temperature` too high C) Private DNS D) Vector quantization
18. Which Content Understanding `fieldSchema` method extracts exact verbatim text vs. summarizing? A) `extract` vs. `generate` B) `delete` vs. `drop` C) `read` vs. `write` D) `ping` vs. `curl`
19. Which Document Intelligence model is purpose-built for US W-2 tax forms? A) `prebuilt-tax.us.w2` B) `prebuilt-read` C) `gpt-image-1` D) Custom Speech
20. How do you prevent page headers/footers ("Confidential Page 4") from polluting RAG embeddings? A) Strip header/footer layout roles before chunking/embedding B) Keep them in every chunk C) Set `temperature=0` D) Disable Hybrid Search
21. What is the benefit of **Incremental Enrichment Caching** in an AI Search Skillset? A) Avoids re-running expensive unchanged skills (like OCR) when editing downstream skills B) Disables RBAC C) Doubles storage D) Increases `429`
22. Which vector compression technique reduces RAM on 10M+ vector indexes? A) Scalar or Binary Quantization B) Deleting vectors C) Switching to CSV D) Increasing `max_tokens`
23. When is **Push ingestion** (`merge_or_upload_documents`) preferred over a Pull Indexer? A) Custom Content Understanding pipelines or bespoke ACLs/chunking B) Zero-code Blob sync C) Never D) Only for DNS
24. How do you verify an agent's reasoning pipeline without demanding raw private CoT? A) Evaluate observable intermediate plans, tool calls, and final outputs against ground truth B) Demand hidden tokens C) Check HTTP 200 only D) Guess
25. Before scheduling the real AI-103 exam, what should you verify on Microsoft Learn? A) Current passing score, duration, exam format, and Microsoft Learn in-exam access rules B) Only `.venv` C) Only `git` version D) Nothing
