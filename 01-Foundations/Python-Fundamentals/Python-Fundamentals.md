# Python Foundations for Azure AI Engineering

**Module ID:** `FND.06` | **Scope:** Prerequisite Foundation (Supports All Labs & Domains)  
**Last Verified:** 2026-12-01

---

## 1. Introduction

Exam AI-103 explicitly expects **Python application development experience**. You don't need to be a Python compiler expert, but you must be comfortable with **virtual environments, type hints, JSON, REST APIs, `async/await`, exception handling, logging, environment variables, and unit testing**—because every Microsoft Foundry SDK example and lab uses these patterns.

---

## 2. Learning Objectives

After completing this lesson, you will be able to:
- Create and isolate Python virtual environments (`.venv`) and manage dependencies (`requirements.txt`).
- Use **type hints**, **dataclasses**, **JSON serialization**, and **structured logging**.
- Load configuration safely from **environment variables** (`os.getenv` / `python-dotenv`).
- Handle API failures (`429`, `5xx`, timeouts) with **exception handling** and **retries**.
- Write and run **unit tests** with `pytest` or `unittest` (including mocking cloud calls).

---

## 3. Prerequisites

- Python installed locally (detected in this workspace: `Python 3.14.7`).

---

## 4. Detailed Conceptual Explanation

### Virtual Environments & Dependencies
Never install project packages globally. Use `python -m venv .venv` so each project has clean, reproducible dependencies pinned in `requirements.txt`.

### Environment Variables & `.env`
Configuration (`PROJECT_ENDPOINT`, `MODEL_DEPLOYMENT_NAME`) lives in environment variables—never hardcoded. Locally, `python-dotenv` loads `.env` (which is git-ignored), while `.env.example` documents required keys without values.

### Async Programming (`asyncio`)
AI API calls are I/O-bound (waiting on network + token streaming). Using `async def` and `await` lets your app handle concurrent user requests or parallel tool calls without blocking threads.

### Resilience & Exception Handling
Cloud AI endpoints enforce rate limits (`429 Too Many Requests`). Production Python code catches transient HTTP/SDK exceptions (`HttpResponseError`, `RateLimitError`) and applies **exponential backoff with jitter**.

---

## 5. Technical Internals: Resilient SDK Call Pattern

```mermaid
flowchart LR
  Call["App Calls Foundry SDK"] --> Try{"Try Request"}
  Try -->|200 OK| Parse["Validate JSON / Output"]
  Try -->|429 / 503| Retry{"Retries Left?"}
  Retry -->|Yes| Wait["Exponential Backoff + Jitter"] --> Try
  Retry -->|No| Err["Log & Return Graceful Fallback"]
  Try -->|401 / 403| AuthErr["Fail Fast: Fix Entra RBAC / Auth"]
```

---

## 6. Architecture Diagram
*(See Section 5 above for the resilient Python SDK call flow.)*

---

## 7. Azure Services Involved

- **Microsoft Foundry Python SDK:** `azure-ai-projects`, `azure-identity`, `openai`.
- **Azure AI Search / Document Intelligence / Speech SDKs:** Follow identical `azure-core` patterns (`DefaultAzureCredential`, `HttpResponseError`, async variants under `.aio`).

---

## 8. Real-World Examples

- **Parallel Document Summarization:** Using `asyncio.gather()` to summarize 10 PDFs concurrently while respecting rate limits via `asyncio.Semaphore`.
- **Unit Testing Without Cloud Spend:** Using `unittest.mock` to test RAG prompt construction and JSON parsing locally before calling Azure.

---

## 9. Python Implementation

Local-only Python module demonstrating **env config, structured logging, retry with exponential backoff, and async execution**:

```python
import asyncio
import logging
import os
import random
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("ai103")

@dataclass(frozen=True)
class AppConfig:
    project_endpoint: str
    model_deployment: str

    @classmethod
    def from_env(cls) -> "AppConfig":
        endpoint = os.getenv("PROJECT_ENDPOINT", "https://localhost.mock/api/projects/demo")
        model = os.getenv("MODEL_DEPLOYMENT_NAME", "gpt-4o-mini")
        return cls(project_endpoint=endpoint, model_deployment=model)

async def call_with_retry(fn, max_retries: int = 3):
    for attempt in range(max_retries):
        try:
            return await fn()
        except TimeoutError as exc:
            if attempt == max_retries - 1:
                raise
            delay = (2 ** attempt) + random.uniform(0, 0.25)
            logger.warning("Transient error (%s). Retrying in %.2fs...", exc, delay)
            await asyncio.sleep(delay)

async def main() -> None:
    cfg = AppConfig.from_env()
    logger.info("Loaded config for model=%s", cfg.model_deployment)
    result = await call_with_retry(lambda: asyncio.sleep(0.01, result={"status": "ok"}))
    logger.info("Result: %s", result)

if __name__ == "__main__":
    asyncio.run(main())
```

---

## 10. Azure Portal Implementation

Not applicable (local Python development setup; see [Lab 01](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-01-Python-and-Azure-Setup/README.md) for connecting to Microsoft Foundry).

---

## 11. SDK/API Examples

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install azure-ai-projects azure-identity python-dotenv
```

---

## 12. Security and Cost Considerations

- **Never log sensitive prompts or PII** at `INFO` level in production; redact or use secure audit sinks.
- **Mock in unit tests:** Never hit billable Azure endpoints inside automated `pytest` CI unit tests unless running an explicit integration suite.

---

## 13. Comparison with Related Technologies

| Pattern | Sync (`def`) | Async (`async def`) |
|---|---|---|
| **Best For** | Simple CLI scripts, single-request notebooks | Web APIs (FastAPI), parallel tool/RAG calls |
| **Azure SDK Namespace** | `azure.ai.projects` | `azure.ai.projects.aio` |

---

## 14. Common Mistakes

- Committing `.env` or API keys to Git.
- Retrying `401 Unauthorized` or `400 Bad Request` in a loop (only retry transient errors like `429` and `5xx`).
- Blocking an `async` event loop with synchronous `time.sleep()` instead of `await asyncio.sleep()`.

---

## 15. Troubleshooting

- **`ModuleNotFoundError`:** Ensure `.venv` is activated (`which python` / `Get-Command python`).
- **`KeyError` on `os.environ["PROJECT_ENDPOINT"]`:** Verify `.env` exists and `load_dotenv()` was called before reading env vars.

---

## 16. Examination Preparation

- Expect Python snippets using `DefaultAzureCredential()`, `os.environ[...]`, `AIProjectClient`, and `.get_openai_client()`.
- Know the difference between **4xx client/auth errors** (don't retry blindly) vs. **429/5xx transient errors** (retry with exponential backoff).

---

## 17. Practice Questions

### Beginner (5)
1. **Why do we use a Python virtual environment (`.venv`)?**
   - A) To isolate project dependencies and avoid version conflicts
   - B) To speed up the CPU
   - C) To bypass Azure RBAC
   - D) To replace Git
2. **Which file should be committed to Git to document required environment variables without exposing secrets?**
   - A) `.env`
   - B) `.env.example`
   - C) `secrets.py`
   - D) `id_rsa`
3. **Which standard library module parses JSON strings into Python dicts?**
   - A) `csv`
   - B) `json`
   - C) `math`
   - D) `os`
4. **What does `os.getenv("KEY", "default")` return if `"KEY"` is not set?**
   - A) Raises `KeyError`
   - B) Returns `"default"`
   - C) Returns `0`
   - D) Crashes Python
5. **Which keyword defines a coroutine in Python?**
   - A) `sync def`
   - B) `async def`
   - C) `thread def`
   - D) `lambda`

### Intermediate (5)
6. **Which HTTP status codes should your retry logic target with exponential backoff?**
   - A) `400` and `401`
   - B) `429` (Too Many Requests) and `5xx` (Server/Transient errors)
   - C) `404`
   - D) `200`
7. **Why add random jitter to exponential backoff?**
   - A) To prevent thundering-herd retry spikes when many clients retry at the exact same millisecond
   - B) To increase temperature
   - C) To encrypt JSON
   - D) To skip logging
8. **What happens if you call `time.sleep(5)` inside an `async def` function?**
   - A) It runs concurrently
   - B) It blocks the entire event loop, stalling all other async tasks
   - C) It raises `SyntaxError`
   - D) It cancels RBAC
9. **How do you test a Python function that calls an Azure AI SDK without incurring cloud charges?**
   - A) Use `unittest.mock` (or dependency injection) to return deterministic mock responses
   - B) Call production GPT-4o 1,000 times
   - C) Skip testing
   - D) Disable `pytest`
10. **Where do async Azure SDK clients typically live?**
    - A) Under `.aio` (e.g., `azure.ai.projects.aio`)
    - B) Under `.sync`
    - C) Under `.legacy`
    - D) Under `.http`

### Advanced Scenario-Based (5)
11. **A FastAPI service calls Microsoft Foundry synchronously inside an `async` route, causing severe throughput drops under load. What is the fix?**
    - A) Switch to the async Foundry client (`azure.ai.projects.aio`) and `await` I/O calls
    - B) Increase `temperature`
    - C) Add `time.sleep(1)`
    - D) Use `print()` instead of `logging`
12. **Your batch script processes 500 documents concurrently with `asyncio.gather()` and immediately hits `429 Too Many Requests`. What Python concurrency control should you add?**
    - A) `asyncio.Semaphore(N)` to bound concurrent in-flight requests + exponential backoff on `429`
    - B) Remove `await`
    - C) Increase `max_tokens`
    - D) Switch to `json.dumps()`
13. **A developer accidentally commits `.env` containing an Azure key to a public repo. What are the immediate remediation steps?**
    - A) Revoke/rotate the key immediately (and migrate to `DefaultAzureCredential` / Managed Identity), remove `.env` from git tracking/history, and add `.env` to `.gitignore`
    - B) Just delete `.env` locally
    - C) Rename `.env` to `.env.txt`
    - D) Set `temperature=0`
14. **Your RAG pipeline throws `json.JSONDecodeError` intermittently when parsing model output. How should you harden it?**
    - A) Use JSON Schema structured outputs on the API call + wrap parsing in `try/except json.JSONDecodeError` with validation and fallback/retry
    - B) Ignore the exception with `pass`
    - C) Increase `temperature`
    - D) Switch to `csv`
15. **You need to ensure all Azure SDK calls in a microservice respect a 15-second SLA timeout. What should you configure?**
    - A) Pass explicit request timeouts on the HTTP/SDK client and handle `TimeoutError` / `asyncio.wait_for` gracefully
    - B) Never set timeouts
    - C) Use `while True:`
    - D) Disable logging

<details>
<summary><strong>Answer Key & Detailed Explanations (Click to Expand)</strong></summary>

1. **A** — Virtual environments isolate dependencies per project.
2. **B** — `.env.example` documents keys safely without secrets.
3. **B** — `json` handles JSON parsing/serialization.
4. **B** — `os.getenv` returns the fallback default when unset.
5. **B** — `async def` defines an async coroutine.
6. **B** — Retry transient `429` and `5xx` errors; fail fast on `400/401/403/404`.
7. **A** — Jitter spreads out retries to avoid thundering-herd collisions.
8. **B** — `time.sleep` blocks the event loop; use `await asyncio.sleep()`.
9. **A** — Mocking/DI keeps unit tests fast, deterministic, and free.
10. **A** — Async Azure SDK clients reside in `.aio` submodules.
11. **A** — Use `.aio` async clients inside async web frameworks.
12. **A** — `asyncio.Semaphore` caps concurrency while backoff handles `429`s.
13. **A** — Rotate compromised keys immediately, move to keyless auth, and scrub git history.
14. **A** — Enforce schema at generation time and handle parse errors defensively.
15. **A** — Explicit timeouts prevent hung workers and enforce SLAs.

</details>

---

## 18. Official Microsoft References

- [Azure SDK for Python Overview](https://learn.microsoft.com/en-us/azure/developer/python/sdk/azure-sdk-overview)
- [`azure-ai-projects` Python Package](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-projects-readme)

---

## 19. Revision Summary

- **Isolate** with `.venv`; **configure** via `.env` (never commit secrets).
- **Resilience:** Retry `429`/`5xx` with exponential backoff + jitter; fail fast on `401/403`.
- **Async:** Use `.aio` clients + `asyncio.Semaphore` for bounded concurrency.
