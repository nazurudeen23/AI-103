# Lab 08: Image Understanding, Accessibility, & Visual Safety

**Lab ID:** `LAB.08` | **Exam Objectives Covered:** `D3.1.01`–`D3.3.10`  
**Cost Protection:** Runs **100% locally (\$0)** validating multimodal payloads, WCAG alt-text rules, and visual safety/watermark policy checks.

## 1. Lab Objective
Build multimodal vision payloads (single/multi-image, `detail` control), enforce WCAG alt-text length/style rules, and screen visual metadata for safety & watermarks.

## 2. Prerequisites
- [Image Understanding & VQA](file:///d:/research/AI-103/04-Domain-3-Computer-Vision/03-Image-Understanding/Image-Understanding-and-VQA.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Imgs["Image URLs"] --> Safe["Safety & Injection Screen"]
  Safe --> Payload["Multimodal Payload Builder"]
  Payload --> WCAG["WCAG Alt-Text Validator"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Microsoft Foundry Multimodal LLM + Azure AI Content Safety.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/vision_workflow.py
```

## 9. Expected Output
Validates WCAG alt-text (`<= 125` chars, no `"image of"` prefix) and multimodal message payload.

## 10. Validation & 11. Negative Tests
Rejects `"Image of a cat"` or >125-char alt-text; rejects unsupported `detail` values.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D3.2.01`–`D3.2.11`, `D3.3.01`–`D3.3.10`
