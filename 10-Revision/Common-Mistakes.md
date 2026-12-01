# Common AI-103 Exam & Engineering Mistakes

1. **Passing `Reader` RBAC for inference** → Use `Cognitive Services OpenAI User` or `Azure AI User`.
2. **Leaving `disableLocalAuth = false`** → API keys still work even if your app uses `DefaultAzureCredential`.
3. **Relying on system prompts for document ACLs** → Enforce security filters inside **Azure AI Search** queries.
4. **Exposing `approved: bool` in LLM tool schemas** → Enforce HITL approval **server-side**.
5. **Using different embedding models for index vs. query** → Always use the exact same model (or Integrated Vectorization).
6. **Passing raw word-level OCR polygons to an agent** → Strip polygons; return compact JSON.
7. **Requiring raw private CoT disclosure** → Evaluate observable intermediate outputs + final accuracy instead.
8. **Forgetting `Index Projections` in AI Search Skillsets** → 1 PDF won't split into $N$ searchable chunk records.
