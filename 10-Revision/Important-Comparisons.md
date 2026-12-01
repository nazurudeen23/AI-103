# AI-103 Important Service & Concept Comparisons

| Pair | Option A | Option B | Exam Decision Rule |
|---|---|---|---|
| **RAG vs. Fine-Tuning** | RAG: injects live/private facts + citations | Fine-Tuning: adapts style/format/jargon | Fresh/private facts → **RAG**; style/format → **Fine-Tuning** |
| **LLM vs. SLM** | LLM: complex reasoning, planning | SLM (Phi-4/mini): fast, cheap, routing | Simple classification/edge → **SLM**; complex → **LLM** |
| **Vector vs. Hybrid Search** | Vector: synonyms, conceptual | Hybrid: BM25 + Vector (RRF) | Exact SKUs + concepts → **Hybrid + Semantic Ranker** |
| **Doc Intel vs. Content Understanding** | Doc Intel: prebuilt tax/ID/W2, dense OCR | Content Understanding: docs+img+audio+video custom schemas | Mixed media + zero-shot schema → **Content Understanding** |
| **Managed Identity vs. API Key** | MI: keyless Entra ID, auto-rotated | API Key: static shared secret | Production Azure → **MI + `disableLocalAuth=true`** |
| **Workflow vs. Agent** | Workflow: code controls steps | Agent: model chooses tools/steps | Known fixed steps → **Workflow**; dynamic → **Agent** |
| **Single vs. Multi-Agent** | Single: <10 tools, 1 persona | Multi: specialized roles/RBAC | Start **Single**; split only when roles/permissions diverge |
