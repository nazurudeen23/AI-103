# AI-103 Spaced-Repetition Flashcards

1. **Q:** What is `AIProjectClient` (`azure-ai-projects`)?  
   **A:** Unified Microsoft Foundry project entry point providing `.get_openai_client()`, `.agents`, `.deployments`, `.connections`, `.datasets`, `.indexes`.
2. **Q:** Standard vs. Data Zone vs. Global Standard vs. PTU?  
   **A:** Standard = single region pay-per-token; Data Zone = US/EU boundary pay-per-token; Global Standard = max global quota; PTU = reserved capacity for guaranteed latency.
3. **Q:** How do you enforce true keyless auth in Foundry?  
   **A:** `DefaultAzureCredential()` + Managed Identity + least-privilege RBAC (`Cognitive Services OpenAI User` / `Azure AI User`) + `disableLocalAuth = true`.
4. **Q:** Why `Hybrid Search + Semantic Ranker` over pure Vector Search?  
   **A:** Hybrid fuses BM25 (exact SKUs/IDs) + Vector (synonyms) via RRF, then Semantic Ranker reranks top ~50 candidates.
5. **Q:** High Groundedness (4.8) + Low Relevance (2.0) in RAG?  
   **A:** Retrieval is returning off-topic chunks; fix chunking, Hybrid+Semantic search, or query formulation.
6. **Q:** Low Groundedness (2.0) + High Relevance (4.5) in RAG?  
   **A:** LLM is fabricating details outside retrieved context; set `temperature=0.0` and tighten grounding prompt.
7. **Q:** Document Intelligence `prebuilt-layout` vs. Azure Content Understanding?  
   **A:** `prebuilt-layout` = specialized OCR/tables/Markdown; Content Understanding = unified schema-driven (`extract`/`generate`/`classify`) across docs, images, audio, and video.
8. **Q:** How do you defend against multimodal indirect prompt injection?  
   **A:** Prompt Shields on image/doc inputs + untrusted-data delimiters + server-side tool allowlists + HITL approval.
9. **Q:** How do you evaluate reasoning models without exposing private CoT?  
   **A:** Evaluate observable intermediate outputs (plans, tool calls, JSON) and final accuracy against ground truth.
10. **Q:** Cascaded Speech Agent vs. Native Voice/Realtime Agent?  
    **A:** Cascaded (STT→Agent→TTS) supports Custom Speech & text guardrails; Native Voice offers <400ms latency, audio tone awareness, and barge-in.
