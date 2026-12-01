# Image Generation & Mask-Based Editing (Objectives D3.1.01, D3.1.02, D3.1.05 – D3.1.08, D3.1.10, D3.1.12)

**Domain:** 3 — Implement computer vision solutions (10–15%)  
**Subdomain:** 3.1 Design and implement image and video generation solutions  
**Objectives Covered:** `D3.1.01`, `D3.1.02`, `D3.1.05`–`D3.1.08`, `D3.1.10`, `D3.1.12` (8 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Microsoft Foundry provides generative image models (e.g., `gpt-image-1` / DALL-E-class deployments) for creating marketing visuals, product mockups, and **mask-based inpainting/editing** directly from Python applications.

## 2. Learning Objectives
- Generate images from **text prompts** (`D3.1.01`) and **reference media** (`D3.1.02`).
- Implement **image editing workflows**, **inpainting**, **mask-based editing**, and **prompt-driven modifications** (`D3.1.05`–`D3.1.08`).
- Configure **image-generation controls** and **editing parameters** (`size`, `quality`, `n`, `response_format`) (`D3.1.10`, `D3.1.12`).

## 3. Prerequisites
- [Models & Foundry SDK](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/01-Models-and-Deployments/Models-and-Foundry-SDK.md)

## 4. Detailed Conceptual Explanation
- **Text-to-Image (`images.generate`):** Converts a descriptive prompt into an image with controls for `size` (e.g., `1024x1024`), `quality` (`standard`/`hd`/`high`), `n` (count), and `output_format` (`png`/`jpeg`).
- **Image Editing & Inpainting (`images.edit`):** Supply an original image + a **transparent alpha-channel mask** (transparent pixels = region to regenerate, opaque pixels = preserve) + a modification prompt (`D3.1.06`, `D3.1.07`).
- **Reference-Media Generation (`D3.1.02`):** Pass reference images (e.g., product photo or style reference) to preserve brand consistency while changing background or composition.

## 5. Technical Internals
```mermaid
flowchart LR
  Prompt["Text Prompt +<br/>Controls (size, quality)"] --> Gen["images.generate()"]
  Orig["Original Image +<br/>Alpha Mask (Transparent Region)"] --> Edit["images.edit() (Inpainting)"]
  Prompt --> Edit
  Gen --> Safety["Visual Content Safety Filter"]
  Edit --> Safety
  Safety --> Out["Generated PNG / URL + Watermark/Metadata"]
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Microsoft Foundry** (Image generation model deployments)
- **Azure AI Content Safety** (Prompt & generated-image safety filtering)

## 8. Real-World Examples
- E-commerce studio replaces cluttered warehouse backgrounds around a product photo using mask-based inpainting while keeping the product pixels untouched.

## 9. Python Implementation
```python
def build_image_request(prompt: str, size: str = "1024x1024", quality: str = "high") -> dict[str, str]:
    if size not in {"1024x1024", "1536x1024", "1024x1536"}:
        raise ValueError(f"Unsupported size: {size}")
    return {"prompt": prompt, "size": size, "quality": quality}
```

## 10. Azure Portal Implementation
In **Microsoft Foundry** → **Playgrounds → Images**: test text-to-image prompts, upload reference/mask images, and inspect generated outputs and safety filter outcomes.

## 11. SDK/API Examples
`openai_client.images.generate(model="gpt-image-1", prompt="...", size="1024x1024")` and `openai_client.images.edit(model="gpt-image-1", image=open("img.png","rb"), mask=open("mask.png","rb"), prompt="...")`.

## 12. Security and Cost Considerations
- High-resolution (`hd`/`high`) and multi-image (`n > 1`) calls cost more; always validate prompts with content safety and apply provenance/C2PA watermarks (`D3.3.07`).

## 13. Comparison with Related Technologies
| Capability | API Operation | Input |
|---|---|---|
| **Create from scratch** | `images.generate` | Text prompt |
| **Modify specific region** | `images.edit` (Inpainting) | Original image + alpha mask + prompt |

## 14. Common Mistakes
- Passing a black-and-white mask without an **alpha channel** (transparent region) for inpainting.

## 15. Troubleshooting
- **Entire image regenerated instead of masked area:** Ensure the mask image is PNG with RGBA alpha channel where transparent (`alpha=0`) marks the area to edit.

## 16. Examination Preparation
- *"Regenerate only the background while keeping the foreground product unchanged"* → **Mask-based editing / Inpainting (`images.edit`)**.

## 17. Practice Questions
### Beginner (5)
1. Which operation creates a new image solely from a text description? A) `images.generate` B) `images.ocr` C) `speech.synthesize` D) `search.index`
2. What is inpainting? A) Editing/regenerating a masked region of an existing image B) Extracting text from PDFs C) Translating audio D) Compressing JSON
3. Which PNG channel defines the editable region in a mask? A) Alpha (transparency) channel B) Audio channel C) DNS record D) Temperature
4. Which parameter controls output resolution? A) `size` B) `top_p` C) `max_tokens` D) `seed`
5. Which service filters unsafe image prompts and outputs in Foundry? A) Azure AI Content Safety B) Azure Bastion C) Key Vault D) AI Search
### Intermediate (5)
6. A developer's `images.edit` call fails because the mask is an RGB JPEG without transparency. What is the fix? A) Convert the mask to RGBA PNG with `alpha=0` over the region to regenerate B) Increase `temperature` C) Switch to `Standard` SKU D) Remove the prompt
7. How do you maintain a product's exact shape/logo while placing it in a new studio setting? A) Supply the product photo as reference media / mask out only the background for inpainting B) Use text-to-image only C) Run OCR D) Use TTS
8. Which parameter reduces per-image generation cost during prototyping? A) Lower `quality` (e.g., `standard`/`medium`) and `n=1` B) `quality="hd"`, `n=4` C) PTU D) `max_tokens=10`
9. What happens if a prompt requests copyrighted brand logos or violent imagery? A) Content safety / copyright filters block the request B) Returns 200 with blank image C) Disables RBAC D) Retrains model
10. Why store generated assets in Azure Blob Storage rather than returning transient URLs? A) Temporary generation URLs expire; Blob Storage provides durable, RBAC-protected hosting B) Blob is free always C) URLs are 10MB D) Python requires it
### Advanced Scenario-Based (5)
11. A marketing app lets users highlight a jacket in a photo and change its color via text. Which workflow implements this? A) Frontend exports an RGBA PNG mask (transparent over the jacket) → backend calls `images.edit` with original image, mask, and prompt B) Call `images.generate` with text only C) Run Document Intelligence D) Use Speech SDK
12. Users generate 10,000 product banners/day and costs spike. How do you optimize? A) Use `n=1`, `standard` quality for drafts, cache repeated prompt outputs in Blob Storage, and enforce per-user quotas via APIM B) Set `n=4` always C) Disable safety filters D) Switch to video generation
13. An enterprise requires proof that generated marketing images are AI-created. What should be applied? A) C2PA Content Credentials / watermarking (`D3.3.07`) and provenance metadata B) Remove EXIF data C) Set `temperature=0` D) Use JPEG only
14. A reference-image workflow occasionally alters the brand's logo text. What safeguard helps? A) Mask out the logo as opaque (preserved) in inpainting + run a post-generation multimodal check/OCR to verify logo integrity B) Raise `temperature` C) Remove the mask D) Use TTS
15. Image generation fails with `ModelNotAvailableInRegion` in `canadacentral`. What is the cause? A) Image generation models are region-specific; deploy in a supported Foundry region and connect via project/APIM B) Python 3.14 error C) Missing Private DNS D) Wrong `top_p`

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Image Generation in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/dall-e)

## 19. Revision Summary
- `images.generate` = text-to-image; `images.edit` = RGBA alpha-mask inpainting.
- Store outputs durably in Blob Storage and apply watermarks/provenance.
