# AI-103 Mock Exam 02 (Timed Practice)

**Questions:** 25 (Weighted across Domains 1–5) | **Suggested Time:** 45 minutes | **Internal Target:** ≥ 85% (22/25)  
*Do not open [Mock-Exam-02-Answer-Key.md](file:///d:/research/AI-103/09-Exam-Preparation/Mock-Exam-02/Mock-Exam-02-Answer-Key.md) until you submit your answers.*

1. A Foundry project needs to query an AI Search index over Private Endpoints with public access disabled. What must accompany the Private Endpoint? A) Private DNS Zone B) Public IP C) `temperature=0` D) API Key
2. You pin `gpt-4o` version `"2024-08-06"` in Prod. Why? A) Prevent unvalidated behavior shifts from auto-upgrades B) Disable logging C) Increase TPM D) Bypass RBAC
3. Which CI/CD auth method avoids storing long-lived client secrets in GitHub Actions? A) OIDC Workload Identity Federation B) Plaintext `.env` C) Personal `az login` D) `Owner` key
4. Which Azure service load-balances across 3 regional Foundry deployments with `429` circuit breaking? A) Azure API Management (APIM) B) Azure Key Vault C) Azure DNS D) Blob Storage
5. An agent re-sends 25 turns of raw history per call, spiking costs. Fix? A) Sliding-window + summary compression B) Raise `max_tokens` C) Raise `temperature` D) Remove tools
6. What happens if `temperature=0.0` and `response_format` JSON Schema are both set? A) Maximizes deterministic, schema-valid JSON output B) Disables content filters C) Doubles latency D) Breaks UTF-8
7. Which method on `AIProjectClient` retrieves an OpenAI-compatible client? A) `.get_openai_client()` B) `.get_sql()` C) `.get_blob()` D) `.get_dns()`
8. Why strip word-level bounding polygons before returning extracted doc data to an agent? A) Prevents wasting agent context tokens B) Agents cannot read numbers C) Disables citations D) Increases `429`
9. An agent fails because it passes `"NYC"` instead of `"New York"`. Which evaluation category catches this? A) Tool Call Accuracy B) Fluency C) TTS rate D) Image resolution
10. You want OTel latency/token metrics in App Insights *without* storing raw patient prompts. Setting? A) Disable GenAI content recording (`AZURE_TRACING_GEN_AI_CONTENT_RECORDING_ENABLED=false`) B) Turn off OTel C) Log to public Blob D) Use `print()`
11. When should you prefer a deterministic generative workflow over an autonomous agent? A) When steps are known upfront and predictability/latency are critical B) Never C) Only for images D) When you want random tool order
12. Which RBAC role grants read-only query access to Azure AI Search? A) `Search Index Data Reader` B) `Owner` C) `Contributor` D) `Billing Reader`
13. How do you detect silent data drift in a RAG app where all HTTP codes are `200 OK`? A) Scheduled continuous AI evaluations (Groundedness, Relevance) on production samples B) Check CPU % C) Raise `top_p` D) Check `pip list`
14. A healthcare app must redact patient MRNs before analytics. Parameter on `recognize_pii_entities`? A) `domain_filter="phi"` B) `temperature=0` C) `detail="high"` D) `stream=True`
15. Which Multimodal parameter reduces image token cost for coarse indoor/outdoor classification? A) `detail="low"` B) `detail="high"` C) `n=4` D) `max_tokens=4000`
16. Video generation jobs take 90s. How should a web API serve them? A) Async `202 Accepted` + background polling worker + Blob archival B) Synchronous 90s HTTP wait C) Convert to CSV D) Use `recognize_once()`
17. Which Content Understanding mode compares an inspection photo against a reference PDF standard? A) Pro-mode pipeline B) Single-task OCR C) Azure Translator D) Key Vault
18. How do you boost STT recognition of 30 new product names without full Custom Speech training? A) `PhraseListGrammar` B) SSML C) `temperature=0` D) BM25
19. Which STT architecture provides < 400ms latency and natural barge-in? A) Native Realtime / Foundry Voice Agent B) Batch Transcription C) Email D) Document Intelligence
20. Which AI Search setting is needed so OCR Skill receives pages from scanned PDFs? A) `image_action="generateNormalizedImages"` B) `temperature=0` C) `top_p=1` D) `n=1`
21. You index with `text-embedding-3-large` and query with `text-embedding-3-small`. Result? A) Dimension/vector-space mismatch breaking retrieval B) Better recall C) Free queries D) Auto-fix
22. Which Search feature guarantees query-time and index-time embeddings always match? A) Integrated Vectorization B) Regex C) `temperature=0` D) SSML
23. An extracted invoice total has `confidence=0.58`. Best action? A) Route to Human-in-the-Loop review B) Auto-post to ERP C) Round up D) Crash
24. How do you protect an agent's `http_get` tool from SSRF (`169.254.169.254`)? A) Domain allowlist + block private/link-local IPs in tool code B) `temperature=0` C) `max_tokens=50` D) Disable logs
25. Which Search metric/cutoff prevents low-relevance chunks from entering the RAG prompt? A) Minimum `@search.reranker_score` threshold B) `max_tokens` C) `top_p` D) `frequency_penalty`
