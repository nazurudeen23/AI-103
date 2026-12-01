# Video Analysis, Segmentation, & Interpretation (Objectives D3.2.14 – D3.2.16, D3.2.19 – D3.2.21)

**Domain:** 3 — Implement computer vision solutions (10–15%)  
**Subdomain:** 3.2 Design and implement multimodal understanding workflows  
**Objectives Covered:** `D3.2.14`–`D3.2.16`, `D3.2.19`–`D3.2.21` (6 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Video combines visual frames, temporal motion, and audio/speech. On AI-103, you must know how to **analyze video**, **process video segments**, **interpret events across time**, and **identify objects, components, and regions** using **Azure Content Understanding** and frame-sampling multimodal workflows.

## 2. Learning Objectives
- Perform **video analysis**, **video segment processing**, and **video interpretation** (`D3.2.14`–`D3.2.16`).
- Identify **objects, components, and regions** in video streams (`D3.2.19`–`D3.2.21`).

## 3. Prerequisites
- [Image Understanding & VQA](file:///d:/research/AI-103/04-Domain-3-Computer-Vision/03-Image-Understanding/Image-Understanding-and-VQA.md)

## 4. Detailed Conceptual Explanation
- **Video Segment Processing (`D3.2.15`):** Long videos cannot fit raw into an LLM context. Instead, videos are split into **temporal segments** (scenes, shots, or fixed time windows like 10s–30s), with keyframe extraction + audio transcription.
- **Video Interpretation (`D3.2.16`):** Combining visual keyframes + audio transcript + temporal timestamps to answer *"At what timestamp did the safety violation occur?"* or generate chapter summaries.
- **Azure Content Understanding for Video:** Automatically segments video, extracts audio transcripts, detects objects/regions, and outputs structured JSON per segment!

## 5. Technical Internals
```mermaid
flowchart LR
  Vid["MP4 Video"] --> Seg["Temporal Segmentation<br/>(Shots / Time Windows)"]
  Seg --> KF["Keyframe Extraction"]
  Seg --> ASR["Audio Transcription"]
  KF --> CU["Content Understanding /<br/>Multimodal LLM"]
  ASR --> CU
  CU --> Out["Timestamped JSON:<br/>Segments, Objects, Events"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure Content Understanding in Foundry Tools** (Video analyzers)
- **Azure AI Vision / Multimodal LLMs** (Keyframe analysis)

## 8. Real-World Examples
- **Retail / Warehouse Safety:** Analyzing 8-hour CCTV clips segmented into 1-minute windows to flag forklift near-misses with exact timestamps.

## 9. Python Implementation
```python
def build_video_segments(duration_s: int, window_s: int = 30) -> list[tuple[int, int]]:
    return [(start, min(start + window_s, duration_s)) for start in range(0, duration_s, window_s)]
```

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Content Understanding**: test a prebuilt or custom video analyzer on a sample MP4 to inspect segment-level Markdown and JSON fields.

## 11. SDK/API Examples
Submit video URL/bytes to Content Understanding `analyze` endpoint (async LRO) and parse `contents` segments with `startTimeMs` / `endTimeMs`.

## 12. Security and Cost Considerations
- Sample keyframes smartly (e.g., scene-change detection or 1 fps) rather than sending 30 fps to an LLM.
- Blur faces/license plates if privacy regulations require anonymization before storage.

## 13. Comparison with Related Technologies
| Approach | Best For |
|---|---|
| **Azure Content Understanding (Video)** | Unified segmenting + transcript + custom JSON schema |
| **Manual Keyframe + Multimodal LLM** | Custom sampling logic or specialized visual reasoning |

## 14. Common Mistakes
- Sending 60-minute videos synchronously without segmentation (hits size/timeout limits).

## 15. Troubleshooting
- **Missed brief events:** Increase keyframe sampling rate around motion/scene changes.

## 16. Examination Preparation
- *"Extract timestamped events and transcripts from training videos into JSON"* → **Azure Content Understanding video analyzer**.

## 17. Practice Questions
### Beginner (5)
1. Why split long videos into segments before analysis? A) Manage context/size limits and produce timestamped event outputs B) Increase file size C) Disable audio D) Remove frames
2. What two modalities are combined in video interpretation? A) Visual frames and audio/speech transcripts B) SQL and DNS C) CSS and HTML D) Only text
3. Which Foundry Tool provides built-in video segmentation and schema extraction? A) Azure Content Understanding B) Azure Translator C) Key Vault D) Azure Bastion
4. What metadata makes video search useful in RAG? A) `startTimeMs` / `endTimeMs` timestamps per segment B) `temperature` C) `pip` version D) Subnet mask
5. Why avoid sending every single frame (30 fps) to a multimodal LLM? A) Extreme token cost and redundancy; keyframe/scene sampling is far cheaper B) LLMs reject 30 fps C) Python cannot read 30 fps D) Disables RBAC
### Intermediate (5)
6. A compliance team wants to jump directly to the exact second a speaker mentions "quarterly guidance" in a 2-hour earnings video. What do you index in Azure AI Search? A) Segment-level transcripts + visual descriptions with start/end timestamps B) Whole 2-hour blob as 1 chunk C) Only the thumbnail D) Only `temperature`
7. How does Content Understanding handle video analysis? A) Runs an asynchronous analyzer returning structured segment JSON and Markdown B) Synchronous 1ms call C) Only extracts MP3 D) Requires manual PyTorch training
8. You need to detect whether workers wear hardhats in warehouse footage. What should you extract? A) Object/component/region detections across sampled keyframes B) Audio-only transcript C) Text translation D) Sentiment score
9. What happens if a video has no audio track? A) Visual-only keyframe/segment analysis still extracts visual events and objects B) Everything crashes C) Translator runs instead D) Output is 100% empty
10. How do you protect privacy in workplace safety video analytics? A) Run processing in-region with Private Endpoints, apply face/PII blurring, and restrict RBAC access to raw clips B) Make Blob Storage public C) Disable encryption D) Store keys in `.env`
### Advanced Scenario-Based (5)
11. A media company has 10,000 hours of sports footage and wants natural-language search ("show all penalty kicks in Q2"). Design the architecture. A) Azure Content Understanding video analyzer segments clips + extracts visual/audio events into structured JSON → index segments with timestamps into Azure AI Search (Hybrid) → RAG/Agent answers with deep-linked timestamps B) Upload raw MP4s directly to GPT-4o chat C) Run Document Intelligence D) Use Speech-to-Text only (misses silent plays)
12. A 1-second safety defect is missed by a 0.2 fps (every 5s) keyframe sampler. How do you fix this without 30× cost? A) Trigger higher-fps sampling only on motion/scene-change deltas or use Content Understanding's native video segmentation B) Sample 1 frame per minute C) Increase `temperature` D) Use `detail="low"`
13. Your video pipeline runs out of memory downloading 4GB videos into Container Apps RAM. Fix? A) Stream from Blob Storage / pass SAS or Entra-authorized Blob URI directly to the analyzer B) Increase `max_tokens` C) Convert to Base64 in memory D) Use `print()`
14. A training-video RAG bot cites the right video but users have to scrub 45 minutes to find the answer. What was missed? A) Indexing segment-level chunks with `start_time` / `end_time` metadata and returning timestamped links B) Increasing `top_p` C) Adding more videos D) Fine-tuning
15. You need to inspect both what is shown on a presenter's slide AND what they say. Why is multimodal video analysis required over STT alone? A) STT misses visual diagrams/text on slides; combining keyframes/OCR with audio transcripts captures both B) STT is always broken C) Slides have no pixels D) Video is cheaper than text

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Azure Content Understanding Video Solutions](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/video/overview)

## 19. Revision Summary
- **Video Processing:** Segment into windows → combine keyframes + audio transcript → index with `start/end` timestamps.
- **Azure Content Understanding** automates segmentation and structured JSON extraction.
