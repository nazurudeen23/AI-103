# Image Understanding, Captioning, VQA, & Accessibility (Objectives D3.2.01 – D3.2.11, D3.2.19 – D3.2.21)

**Domain:** 3 — Implement computer vision solutions (10–15%)  
**Subdomain:** 3.2 Design and implement multimodal understanding workflows  
**Objectives Covered:** `D3.2.01`–`D3.2.11`, `D3.2.19`–`D3.2.21` (14 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Modern computer vision in AI-103 combines **multimodal LLMs** (e.g., GPT-4o, Phi-4-multimodal) with **Azure AI Vision / Content Understanding** to perform **visual-context analysis**, **concise & detailed captioning**, **single- and multi-image reasoning**, **Visual Question Answering (VQA) grounded in image evidence**, **WCAG-compliant alt-text & extended descriptions**, and **object/component/region identification**.

## 2. Learning Objectives
- Perform **visual-context analysis** and **image understanding** (`D3.2.01`, `D3.2.02`).
- Generate **single-image** and **multiple-image** captions, both **concise** and **detailed** (`D3.2.03`–`D3.2.06`).
- Implement **VQA grounded in image evidence** (`D3.2.07`, `D3.2.08`).
- Generate **accessible alt-text** and **extended descriptions** meeting accessibility standards (`D3.2.09`–`D3.2.11`).
- Identify **objects, components, and regions** in images (`D3.2.19`–`D3.2.21`).

## 3. Prerequisites
- [Models & Foundry SDK](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/01-Models-and-Deployments/Models-and-Foundry-SDK.md)

## 4. Detailed Conceptual Explanation
- **Single vs. Multi-Image Analysis (`D3.2.03`, `D3.2.04`):** Pass one or multiple `image_url` blocks in a single `user` message to compare before/after photos, inspect multi-angle product defects, or summarize a slide deck.
- **Concise vs. Detailed Captions & Accessibility (`D3.2.05`, `D3.2.06`, `D3.2.09`–`D3.2.11`):**
  - *Alt-text (WCAG):* Concise (< 125 chars), objective, skips `"Image of..."`, conveys functional purpose.
  - *Extended description:* Rich breakdown of charts, diagrams, labels, and spatial layout for screen-reader users.
- **Grounded VQA (`D3.2.07`, `D3.2.08`):** Instruct the model: *"Answer ONLY based on visible evidence in the image; if unreadable or absent, state 'Cannot determine from image.'"*
- **Object / Component / Region Identification (`D3.2.19`–`D3.2.21`):** Use Azure AI Vision / Content Understanding for bounding boxes & coordinates, or multimodal LLMs for semantic component identification.

## 5. Technical Internals
```mermaid
flowchart LR
  Imgs["1 or N Images<br/>(URL / Base64)"] --> Payload["Multimodal Message<br/>(text + image_url parts)"]
  Payload --> MM["Multimodal Model /<br/>Azure AI Vision"]
  MM --> Out{"Output Format"}
  Out -->|Accessibility| Alt["Concise Alt-Text +<br/>Extended Description"]
  Out -->|VQA| Ground["Evidence-Grounded Answer"]
  Out -->|Spatial| Boxes["Objects, Components, Regions"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry** (Multimodal models: GPT-4o, Phi-4-multimodal)
- **Azure AI Vision** (Dense captions, object bounding boxes, spatial regions)

## 8. Real-World Examples
- **CMS Accessibility Pipeline:** Automatically generates WCAG alt-text for simple photos and extended descriptions for complex infographics at upload time.

## 9. Python Implementation
See [Lab 08: Image Understanding](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-08-Image-Understanding/README.md) for executable multi-image payload building, WCAG alt-text validation, and grounded VQA checks.

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Playgrounds → Chat**, attach an image using the paperclip icon and test concise alt-text vs. detailed JSON component extraction.

## 11. SDK/API Examples
`messages=[{"role": "user", "content": [{"type": "text", "text": "..."}, {"type": "image_url", "image_url": {"url": "..."}}]}]`

## 12. Security and Cost Considerations
- High-resolution images (`detail: "high"`) consume significantly more image tokens—use `detail: "low"` for coarse classification and `detail: "high"` only for dense text/charts/defects.
- Screen uploaded images for indirect prompt injection (`D3.3.04`).

## 13. Comparison with Related Technologies
| Need | Best Choice |
|---|---|
| **Reasoning over charts, VQA, multi-image comparison, alt-text** | Multimodal LLM (GPT-4o) |
| **Fast bounding-box coordinates & dense captions at low cost** | Azure AI Vision |
| **Schema-driven extraction across docs/images/video** | Azure Content Understanding |

## 14. Common Mistakes
- Generating alt-text starting with `"An image of..."` or exceeding 125 characters for simple UI thumbnails.
- Using `detail: "high"` on 1,000×1,000 thumbnails where `detail: "low"` is 5× cheaper.

## 15. Troubleshooting
- **Model hallucinates tiny unreadable serial numbers:** Prompt the model to state `"Unreadable"` when text is blurry, and crop/zoom or use `detail: "high"`.

## 16. Examination Preparation
- *"Compare before/after inspection photos"* → **Multiple-image multimodal call**.
- *"WCAG screen-reader support for complex bar charts"* → **Concise alt-text + extended image description**.

## 17. Practice Questions
### Beginner (5)
1. How do you pass multiple images to a multimodal model in one request? A) Include multiple `image_url` entries in the `content` list B) Concatenate base64 strings into one C) Use Speech SDK D) Use BM25
2. What is the recommended style for WCAG alt-text? A) Concise, objective, avoids `"Image of..."` B) 500-word essay C) Raw JSON coordinates D) All caps
3. Which parameter controls image token resolution in OpenAI-compatible vision calls? A) `detail` (`"low"` vs. `"high"`) B) `top_p` C) `presence_penalty` D) `seed`
4. What does VQA stand for? A) Visual Question Answering B) Vector Query Analysis C) Virtual Quota Allocation D) Video Quality Audit
5. Which service excels at returning exact pixel bounding boxes for detected objects? A) Azure AI Vision (or Content Understanding) B) Azure Translator C) Key Vault D) Azure DNS
### Intermediate (5)
6. When is an **extended image description** required instead of only short alt-text? A) For complex diagrams, charts, or infographics where a short sentence cannot convey the data B) For decorative icons C) Never D) Only for MP3s
7. Your VQA app guesses blurry meter readings instead of admitting uncertainty. What fixes this? A) Set `temperature=0.0` and instruct: `"Cite visible evidence only; if illegible, reply UNREADABLE"` B) Increase `temperature=1.5` C) Use `detail="low"` D) Remove system prompt
8. How do you cut vision token costs by >70% when simply classifying whether a photo is indoors vs. outdoors? A) Set `detail="low"` (and/or use an SLM multimodal model) B) Use `detail="high"` C) Send 4 copies D) Increase `max_tokens`
9. A factory QA system compares a reference PCB board photo with a live assembly-line photo to spot missing components. Which pattern fits? A) Multiple-image multimodal prompt passing both reference and inspection images B) Single-image captioning C) Text-only SLM D) Azure Translator
10. What is the difference between concise captions and detailed captions? A) Concise gives a 1-sentence summary (good for alt-text/search); detailed enumerates objects, text, layout, and relationships B) No difference C) Detailed is always < 5 words D) Concise costs more
### Advanced Scenario-Based (5)
11. A university must make 10,000 lecture slide decks (with equations and architecture diagrams) accessible for blind students. What pipeline should you build? A) Multimodal model generates both concise alt-text and structured extended descriptions grounded in slide visuals, reviewed by a human/eval check for accuracy B) Generate 5-word captions only C) Run Speech-to-Text on slides D) Use `detail="low"` on dense equations
12. A field-technician app lets users photograph breaker panels and ask "Which breaker is tripped?" Sometimes the photo is dark and out of focus. How should you design it? A) Grounded VQA prompt (`temperature=0.0`) requiring visible evidence + quality/blur check instructing the user to retake the photo if unreadable B) Always guess Breaker #1 C) Raise `temperature` D) Use video generation
13. You need both exact bounding-box regions of damaged car parts and a natural-language adjuster summary. Which combination works best? A) Azure AI Vision / Content Understanding for region/component detection + Multimodal LLM for grounded summary B) Text-only SLM C) Azure Translator D) Key Vault
14. Sending 2MB raw PNGs via base64 slows down your mobile API. How do you optimize? A) Resize images to model-optimal dimensions before encoding, or pass secure SAS/Entra-accessible URLs B) Increase `max_tokens` C) Convert to BMP D) Disable compression
15. How do you prevent decorative spacer images on a website from cluttering screen readers? A) Classify decorative vs. informative images and emit empty `alt=""` for purely decorative elements per WCAG guidelines B) Generate 200-word descriptions for every spacer C) Delete CSS D) Use TTS

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Vision-Enabled Chat Models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/gpt-with-vision)
- [Azure AI Vision Image Analysis](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis)

## 19. Revision Summary
- `detail="low"` for coarse tasks; `detail="high"` for dense charts/text.
- **Accessibility:** Concise alt-text (< 125 chars, no `"Image of..."`) + extended descriptions for complex charts.
- **Grounded VQA:** `temperature=0.0` + explicit `"Cannot determine"` fallback.
