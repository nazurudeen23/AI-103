# AI-103 Mock Exam 01 (Timed Practice)

**Questions:** 25 (Weighted across Domains 1–5) | **Suggested Time:** 45 minutes | **Internal Target:** ≥ 85% (22/25)  
*Do not open [Mock-Exam-01-Answer-Key.md](file:///d:/research/AI-103/09-Exam-Preparation/Mock-Exam-01/Mock-Exam-01-Answer-Key.md) until you submit your answers.*

### Domain 1 (Questions 1–7)
1. You need keyless authentication from Azure Container Apps to Microsoft Foundry with API keys completely disabled. Which two steps are required? A) `DefaultAzureCredential` + Managed Identity RBAC + `disableLocalAuth=true` B) Store key in `.env` C) Use `Reader` role D) Enable public access
2. Which deployment tier gives predictable, guaranteed P95 latency for steady 24/7 high-volume traffic? A) Standard B) Global Standard C) Provisioned Throughput (PTU) D) Free Tier
3. Your app hits `429` bursts at noon while staying idle at night. Most cost-effective scaling? A) 24/7 peak PTUs B) Pay-as-you-go (`Global Standard`/`Data Zone`) + APIM spillover/backoff C) Disable filters D) Delete index
4. A developer assigned `Reader` to a Managed Identity on Foundry, and inference fails with `403`. Fix? A) Assign `Cognitive Services OpenAI User` / `Azure AI User` B) Assign `Owner` C) Set `temperature=0` D) Restart VM
5. Which Foundry feature blocks indirect prompt injections embedded in retrieved documents? A) Prompt Shields B) Top-p C) HNSW D) SSML
6. Why attach `provenance_doc_ids` and model version to agent trace logs? A) Compliance auditability B) Faster embeddings C) Lower `max_tokens` D) Disable RBAC
7. Which model class optimizes cost and latency for simple 4-way intent classification? A) SLM (Phi-4 / mini) B) Video model C) Frontier reasoning LLM D) Custom Speech

### Domain 2 (Questions 8–15)
8. Which Python class is the unified entry point for Microsoft Foundry projects? A) `AIProjectClient` B) `BlobClient` C) `SearchClient` D) `SpeechConfig`
9. What does `GroundednessEvaluator` detect in a RAG app? A) Fabricated claims not supported by retrieved context B) Slow network C) Missing `.venv` D) High `top_p`
10. When evaluating a reasoning model, should your app require exposing private raw chain-of-thought? A) No—evaluate observable intermediate outputs and final accuracy B) Yes, always C) Only in Prod D) Only with `temperature=2`
11. How do you ensure a financial workflow performs exact tax arithmetic reliably? A) Hybrid: LLM extracts line-item JSON → deterministic Python rules engine computes tax B) Ask LLM to do math in prose C) Raise `temperature` D) Use `top_p=0.9`
12. A tool wrapper exposes `confirm: bool` to the LLM for `delete_account`. What is the flaw? A) Prompt-injected LLM can pass `confirm=true`; enforce HITL server-side B) Python lacks `bool` C) Costs more tokens D) Breaks JSON
13. Which OpenTelemetry signal isolates whether Search, a Tool API, or the LLM caused an 8s delay? A) Distributed tracing child spans B) Total HTTP count C) Billing invoice D) `pip list`
14. Your RAG app scores 4.9 Groundedness but 2.0 Relevance. What is broken? A) Retrieval is returning off-topic chunks B) `temperature=0` C) Safety filters D) `max_tokens`
15. How do you prevent infinite loops in a multi-agent system? A) Enforce `max_handoffs` / `max_steps` and central supervisor state B) Increase `temperature` C) Add more agents D) Disable timeouts

### Domain 3 (Questions 16–18)
16. Which PNG channel marks the region to regenerate in `images.edit` inpainting? A) Alpha (transparency) channel B) Audio channel C) EXIF tag D) DNS TXT
17. What makes image alt-text WCAG-compliant? A) Concise (< 125 chars), objective, no `"Image of..."` prefix B) 500-word essay C) Raw JSON D) All caps
18. Why screen user-uploaded images with Content Safety *before* video generation? A) Block unsafe media before spending expensive video-gen compute B) Increase resolution C) Disable RBAC D) Compress MP4

### Domain 4 (Questions 19–21)
19. Which Azure AI Language feature scores sentiment per product aspect (e.g., battery vs. screen)? A) Opinion mining B) Key Vault C) Speech translation D) OCR
20. Which service translates 5,000 `.docx` manuals preserving layout? A) Azure Translator Document Translation B) SLM C) Image gen D) Speech SDK
21. Which markup controls TTS pronunciation of acronyms like `"AI-103"`? A) SSML B) YAML C) SQL D) CSV

### Domain 5 (Questions 22–25)
22. Which Document Intelligence model outputs clean Markdown preserving tables and headings for RAG? A) `prebuilt-layout` (`DocumentContentFormat.MARKDOWN`) B) `prebuilt-read` C) `images.generate` D) `SpeechRecognizer`
23. In an AI Search Skillset, what maps 1 PDF into N separate vector-searchable chunk documents? A) Index Projections B) Firewall rules C) `temperature` D) SSML
24. Why set `k_nearest_neighbors=50` before Semantic Ranker `top=5`? A) Gives the L2 reranker a rich 50-candidate pool B) Doubles cost C) Disables BM25 D) Forces `temperature=1`
25. Which Foundry Tool extracts custom zero-shot JSON fields + Markdown across PDFs, audio, and video? A) Azure Content Understanding B) Azure DNS C) Azure Bastion D) Key Vault
