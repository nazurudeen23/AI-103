# AI-103 Terminology Glossary

- **Microsoft Foundry (formerly Azure AI Foundry):** Unified Azure platform for model deployments, projects, agents, evaluations, and guardrails.
- **Foundry Tools:** Azure Content Understanding, Azure AI Search, Document Intelligence, Speech, Translator, Language, Vision, Content Safety.
- **PTU (Provisioned Throughput Unit):** Reserved model capacity for predictable latency.
- **Prompt Shields:** Content Safety feature detecting direct jailbreaks and indirect prompt injections (text & images).
- **Groundedness:** Whether a generated answer is strictly supported by retrieved context (hallucination check).
- **Hybrid Search (RRF):** Reciprocal Rank Fusion combining BM25 keyword search and HNSW vector search.
- **Semantic Ranker:** L2 cross-encoder reranking top candidates in Azure AI Search.
- **Index Projections:** Mapping 1 parent document in an AI Search Indexer into $N$ child vector chunks.
- **SSML:** Speech Synthesis Markup Language for controlling TTS pronunciation, pauses, and rate.
- **HITL (Human-in-the-Loop):** Server-side approval gate pausing high-risk agent actions for human sign-off.
