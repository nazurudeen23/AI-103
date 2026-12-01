# Video Generation & Editing Workflows (Objectives D3.1.03, D3.1.04, D3.1.09, D3.1.11, D3.1.12)

**Domain:** 3 — Implement computer vision solutions (10–15%)  
**Subdomain:** 3.1 Design and implement image and video generation solutions  
**Objectives Covered:** `D3.1.03`, `D3.1.04`, `D3.1.09`, `D3.1.11`, `D3.1.12` (5 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Microsoft Foundry supports **video generation models** (e.g., Sora-class deployments) to synthesize short video clips from text prompts or reference media, and to run asynchronous video editing workflows with explicit controls (`duration`, `resolution`, `aspect_ratio`).

## 2. Learning Objectives
- Generate video from **text prompts** (`D3.1.03`) and **reference media** (`D3.1.04`).
- Implement **video editing workflows** (`D3.1.09`) and configure **video-generation controls** (`D3.1.11`, `D3.1.12`).

## 3. Prerequisites
- [Image Generation & Editing](file:///d:/research/AI-103/04-Domain-3-Computer-Vision/01-Image-Generation/Image-Generation-and-Editing.md)

## 4. Detailed Conceptual Explanation
- **Asynchronous Job Pattern:** Unlike chat completions, video generation takes tens of seconds to minutes. The API creates a **generation job** (`POST` → returns `job_id`), and your app **polls** status (`queued` → `processing` → `succeeded`) or uses webhooks before downloading the MP4.
- **Controls (`D3.1.11`, `D3.1.12`):** `n_seconds` / `duration`, `width`/`height` (resolution/aspect ratio), `n_variants`, and `inpaint_items` / reference images or clips for storyboard/video editing (`D3.1.04`, `D3.1.09`).

## 5. Technical Internals
```mermaid
sequenceDiagram
  participant App as Python Worker
  participant Foundry as Foundry Video Endpoint
  participant Blob as Azure Blob Storage
  App->>Foundry: Submit Video Job (prompt, resolution, duration)
  Foundry-->>App: job_id (status=queued)
  loop Poll with Backoff
    App->>Foundry: GET job status
    Foundry-->>App: status=processing -> succeeded (asset_url)
  end
  App->>Blob: Download & Archive MP4 + Provenance
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry** (Video generation model deployments)
- **Azure Blob Storage** (Input reference media & output MP4 archival)
- **Azure Container Apps / Durable Functions** (Async job polling)

## 8. Real-World Examples
- Generating 5-second product hero animations from a static product photo (reference image) + motion prompt.

## 9. Python Implementation
```python
import time

def poll_video_job(get_status_fn, timeout_s: int = 120) -> str:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        status, url = get_status_fn()
        if status == "succeeded":
            return url
        if status in {"failed", "cancelled"}:
            raise RuntimeError(f"Video job ended with status={status}")
        time.sleep(2)
    raise TimeoutError("Video generation timed out.")
```

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Playgrounds → Video**: test prompt, duration, aspect ratio, and reference image/video inputs.

## 11. SDK/API Examples
Submit async job via Foundry REST/OpenAI video generations API, poll until `succeeded`, and download video bytes with Entra bearer auth.

## 12. Security and Cost Considerations
- Video generation is compute-intensive; enforce strict `duration` caps, `n_variants=1` by default, and input/output content safety screening.

## 13. Comparison with Related Technologies
| Capability | Latency | Execution Pattern |
|---|---|---|
| **Image Generation** | Seconds | Synchronous HTTP call |
| **Video Generation** | 30s–Minutes | **Asynchronous Job + Polling/Webhook** |

## 14. Common Mistakes
- Blocking a synchronous web request thread waiting for a 90-second video render (causes HTTP 504 gateway timeouts).

## 15. Troubleshooting
- **Job stuck or rejected by safety:** Check `status` error payload; prompts depicting real public figures or unsafe motion are blocked by visual safety filters.

## 16. Examination Preparation
- *"Video generation from web app"* → **Asynchronous job submission + polling/background worker + Blob archival**.

## 17. Practice Questions
### Beginner (5)
1. Why is video generation implemented as an async job rather than a single synchronous HTTP call? A) Rendering takes 30s–minutes and would time out synchronous HTTP gateways B) Python lacks `requests` C) Video has no bytes D) To disable RBAC
2. What can you pass alongside a text prompt to guide visual consistency in video generation? A) Reference media (image or video clip) B) SQL table C) `.env` file D) Key Vault key
3. Which controls configure video output dimensions and length? A) Resolution/aspect ratio and duration (`n_seconds`) B) `top_p` C) `frequency_penalty` D) BM25
4. Where should generated MP4 files be stored for production delivery? A) Azure Blob Storage (with CDN/SAS or Entra access) B) System prompt C) In-memory dict forever D) `.env`
5. What happens if a video prompt violates content safety? A) Job fails/is rejected by visual safety filters B) Video renders anyway C) Disables filters D) Freezes subscription
### Intermediate (5)
6. A Flask/FastAPI endpoint calls video generation synchronously and users get `504 Gateway Timeout`. What is the fix? A) Return `202 Accepted` with `job_id` immediately and process polling/download in an async background worker B) Increase `temperature` C) Set `n_variants=4` D) Disable HTTPS
7. How should your polling loop wait between status checks? A) Bounded polling interval with backoff and an explicit timeout B) Tight `while True:` with zero sleep C) Infinite loop D) Restart the container
8. Which parameter increases video generation cost most directly? A) Longer duration, higher resolution, and `n_variants > 1` B) `DefaultAzureCredential` C) JSON formatting D) Logging
9. When editing an existing video clip's segment, what workflow applies? A) Video editing / inpainting workflow specifying target frames/region and prompt B) Text-only `chat.completions` C) Azure Translator D) Speech-to-Text
10. Why check regional availability before designing a video-gen architecture? A) Video generation models are only available in select Foundry regions B) All regions are identical C) Only needed for SQL D) Only needed for `.venv`
### Advanced Scenario-Based (5)
11. An e-commerce team wants to animate 500 static shoe photos into 5-second clips nightly. Design the pipeline. A) Batch queue (Azure Storage Queue) → Container Apps Job submits Foundry video jobs using each photo as reference media → polls with bounded concurrency → saves MP4s + C2PA metadata to Blob Storage B) Synchronous browser loop C) Paste PNG bytes into GPT-4o chat D) Use Document Intelligence
12. Your video-polling worker hits `429 Too Many Requests` while checking 100 jobs simultaneously. Fix? A) Increase polling interval (e.g., 5–10s with jitter) and respect `Retry-After` B) Poll every 10ms C) Remove timeouts D) Disable auth
13. Generated videos must carry AI-origin provenance for EU AI Act compliance. What should you retain? A) C2PA/watermark metadata + job ID, prompt, model version, and timestamp in audit logs B) Strip all metadata C) Rename to `.avi` D) Use `temperature=0`
14. Users upload reference photos containing third-party trademarks or unsafe content. Where should screening happen? A) Screen uploaded reference media with visual content safety / brand checks *before* submitting the expensive video-gen job B) Screen only after rendering C) Never screen reference media D) Disable safety filters
15. A video job returns `status="failed"` intermittently. How should the worker handle it? A) Inspect the failure reason (safety vs. transient); do not retry safety blocks, retry transient server errors with bounded backoff B) Retry safety blocks 50 times C) Crash the worker D) Ignore status

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Video Generation in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/video-generation)

## 19. Revision Summary
- Video generation = **Async job submission + polling + Blob Storage archival**.
- Screen reference media **before** submitting jobs; enforce duration/variant caps.
