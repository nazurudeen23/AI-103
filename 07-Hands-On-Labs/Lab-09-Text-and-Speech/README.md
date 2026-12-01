# Lab 09: Text Analysis, PII Redaction, & Speech SSML

**Lab ID:** `LAB.09` | **Exam Objectives Covered:** `D4.1.01`–`D4.1.16`, `D4.2.01`–`D4.2.11`  
**Cost Protection:** Runs **100% locally (\$0)** with deterministic PII redaction, topic/sentiment routing, and XML-safe SSML generation for TTS.

## 1. Lab Objective
Implement a text & speech preprocessing pipeline: redact PII patterns before logging, classify ticket tone/urgency, and generate valid XML-escaped SSML for Azure AI Speech TTS.

## 2. Prerequisites
- [Text Analysis](file:///d:/research/AI-103/05-Domain-4-Text-Analysis/01-Text-Analysis/Language-Model-Text-Analysis.md) & [Speech AI](file:///d:/research/AI-103/05-Domain-4-Text-Analysis/05-Speech-AI/Speech-AI-and-Voice-Agents.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  In["Transcript / Text"] --> PII["PII Redactor"]
  PII --> Tone["Tone & Topic Classifier"]
  Tone --> SSML["XML-Escaped SSML Builder (TTS)"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Azure AI Language + Azure AI Speech + Translator.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/text_and_speech.py
```

## 9. Expected Output
Redacted text + valid XML `<speak>...</speak>` SSML payload.

## 10. Validation & 11. Negative Tests
- XML special chars (`&`, `<`) are properly escaped in SSML.
- Emails and SSNs are masked before logging.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D4.1.01`–`D4.1.16`, `D4.2.01`–`D4.2.11`
