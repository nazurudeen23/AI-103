# Speech AI & Voice Agent Modalities (Objectives D4.2.01 – D4.2.11)

**Domain:** 4 — Implement text analysis solutions (10–15%)  
**Subdomain:** 4.2 Implement speech solutions  
**Objectives Covered:** `D4.2.01` – `D4.2.11` (11 official objectives)  
**Last Verified:** 2026-12-01

---

## 1. Introduction
Speech is a first-class modality in modern Azure AI applications. Exam AI-103 covers **Speech-to-Text (STT)**, **Text-to-Speech (TTS)**, **Custom Speech models**, **Speech Translation**, **multimodal reasoning directly from audio inputs**, and **real-time speech-based agent interactions** (`project_client.agents` / Voice Live / Azure AI Speech).

## 2. Learning Objectives
- Implement **Speech-to-Text (STT)** and **Text-to-Speech (TTS)** (`D4.2.01`, `D4.2.02`).
- Build **speech-based agent interactions** and integrate **speech as an agent modality** (`D4.2.03`, `D4.2.04`).
- Configure **custom speech models** (`D4.2.05`) and perform **multimodal reasoning from audio inputs** (`D4.2.06`).
- Implement **speech translation** and **LLM-based speech translation** (`D4.2.07`, `D4.2.08`).
- Use **Foundry Tools speech capabilities**, design **speech application architecture**, and integrate **audio I/O** (`D4.2.09`–`D4.2.11`).

## 3. Prerequisites
- [Foundry Agents & Memory](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/05-Agents/Foundry-Agents-and-Memory.md)

## 4. Detailed Conceptual Explanation
- **STT & TTS (`D4.2.01`, `D4.2.02`):**
  - *STT:* Real-time streaming (`SpeechRecognizer`) or batch transcription (for recorded call-center audio in Blob Storage) + **diarization** (who spoke when).
  - *TTS:* Neural voices + **SSML** (Speech Synthesis Markup Language) to control pronunciation, pauses, rate, and speaking style.
- **Custom Speech (`D4.2.05`):** Train acoustic/language adaptations for noisy factory floors, regional accents, or specialized medical/aviation vocabulary + phrase lists for quick boost.
- **Speech as an Agent Modality (`D4.2.03`, `D4.2.04`, `D4.2.06`):**
  - *Cascaded Pipeline:* Audio → STT → LLM/Agent → TTS → Audio (flexible, supports any text model & Custom Speech).
  - *Native Speech-to-Speech / Multimodal Audio:* Audio-capable models (e.g., GPT-4o-realtime / Voice Live in Foundry) process audio directly for ultra-low latency, emotion/tone awareness, and natural interruption handling (barge-in).
- **Speech Translation (`D4.2.07`, `D4.2.08`):** `TranslationRecognizer` (real-time speech-to-text/speech translation) or multimodal LLM audio-to-translated-text/speech.

## 5. Technical Internals
```mermaid
flowchart LR
  subgraph Cascaded["Cascaded Speech Agent"]
    Mic1["Audio In"] --> STT["Azure AI Speech (STT)"] --> Agent1["Foundry Agent"] --> TTS["Azure AI Speech (TTS + SSML)"] --> Spk1["Audio Out"]
  end
  subgraph Native["Native Multimodal / Voice Live"]
    Mic2["Streaming Audio"] <-->|WebSocket| RT["Foundry Voice / Realtime Model<br/>(Low-Latency + Barge-in)"]
  end
```

## 6. Architecture Diagram
*(See Section 5 above.)*

## 7. Azure Services Involved
- **Azure AI Speech in Foundry Tools** (STT, TTS, Custom Speech, Speech Translation)
- **Microsoft Foundry Voice / Realtime Multimodal Models** (`.voice_agents` / Realtime API)

## 8. Real-World Examples
- **Drive-Thru / Call-Center Agent:** Uses **Custom Speech** (noisy background + menu jargon) or **Foundry Voice Live** for low-latency barge-in support.

## 9. Python Implementation
See [Lab 09: Text & Speech](file:///d:/research/AI-103/07-Hands-On-Labs/Lab-09-Text-and-Speech/README.md) for SSML generation, audio config validation, and speech-agent pipeline helpers.

## 10. Azure Portal Implementation
In **Speech Studio / Microsoft Foundry**, test Neural Voices, build SSML, upload audio+transcripts for **Custom Speech**, and test Voice Agents.

## 11. SDK/API Examples
`azure.cognitiveservices.speech` (`SpeechConfig`, `AudioConfig`, `SpeechRecognizer`, `SpeechSynthesizer`, `TranslationRecognizer`).

## 12. Security and Cost Considerations
- **Keyless Auth for Speech:** Use Entra ID token (`SpeechConfig(auth_token=..., region=...)` with `DefaultAzureCredential`) instead of subscription keys in production.
- Stream audio chunks rather than buffering entire 1-hour files in memory.

## 13. Comparison with Related Technologies
| Architecture | Latency | Best For |
|---|---|---|
| **Cascaded (STT → Agent → TTS)** | ~1–2s | Custom Speech jargon, deterministic text guardrails |
| **Native Speech-to-Speech / Voice Live** | **< 400ms** | Natural conversation, interruption (barge-in), audio tone |

## 14. Common Mistakes
- Using synchronous single-shot `recognize_once()` for long 30-minute audio instead of `start_continuous_recognition()` or Batch Transcription.

## 15. Troubleshooting
- **Mispronounced acronyms/product names in TTS:** Use **SSML** (`<say-as>`, `<phoneme>`, `<sub alias="...">`).
- **Poor STT accuracy on industry terms:** Add a **PhraseListGrammar** or train a **Custom Speech** model.

## 16. Examination Preparation
- *"Ultra-low latency voice agent with barge-in"* → **Native Realtime / Foundry Voice Agent**.
- *"Noisy warehouse + proprietary part names"* → **Custom Speech (STT)**.
- *"Control TTS pronunciation & pauses"* → **SSML**.

## 17. Practice Questions
### Beginner (5)
1. Which markup language controls TTS pronunciation, pauses, and speaking rate? A) SSML B) HTML C) YAML D) SQL
2. Which Azure Speech method handles short single utterances vs. continuous streams? A) `recognize_once()` vs. `start_continuous_recognition()` B) `images.generate()` C) `hybrid_search()` D) `json.loads()`
3. What does Custom Speech improve? A) STT accuracy for domain vocabulary, accents, and noisy environments B) Image resolution C) Vector search D) Key Vault speed
4. Which recognizer translates spoken audio into another language? A) `TranslationRecognizer` B) `SearchClient` C) `BlobClient` D) `KeyClient`
5. Why use Entra ID auth tokens with `SpeechConfig` in production? A) Avoid hardcoding Speech subscription keys B) Increase volume C) Disable HTTPS D) Reduce sample rate
### Intermediate (5)
6. You need to transcribe 10,000 recorded 1-hour support calls stored in Blob Storage overnight. Which STT mode fits best? A) Batch Transcription API B) `recognize_once()` C) Manual mic input D) TTS
7. How can you quickly boost STT recognition of 50 new product names without full Custom Speech training? A) Attach a `PhraseListGrammar` to the `SpeechRecognizer` B) Set `temperature=0` C) Use SSML D) Increase `max_tokens`
8. What is the main advantage of a native speech-to-speech (Realtime/Voice) model over Cascaded STT→LLM→TTS? A) Lower latency and direct perception of audio tone/emotion + natural barge-in B) Works without audio C) Uses 0 tokens D) Free forever
9. A caller interrupts the voice agent mid-sentence ("barge-in"). What must the audio architecture support? A) Full-duplex streaming + voice activity detection (VAD) to cancel/flush TTS playback immediately B) Blocking synchronous playback C) Batch transcription D) Email fallback
10. When is Cascaded STT → Agent → TTS still preferred over native audio-to-audio? A) When you require Custom Speech for heavy noise/jargon or strict text-layer guardrails/logging before synthesis B) Always slower C) Never D) Only for images
### Advanced Scenario-Based (5)
11. A hospital builds a voice dictation assistant for radiologists using rare Latin anatomy terms in a noisy reading room. Which Speech setup is best? A) Azure AI Speech with Custom Speech (acoustic + language model trained on radiology transcripts) + PhraseListGrammar + Entra token auth B) Generic TTS only C) `recognize_once()` with default model D) Document Intelligence
12. A global live-events app needs real-time spoken English translated into Spanish text captions and synthesized Spanish audio simultaneously. Best choice? A) `TranslationRecognizer` (speech-to-text + target translation) + Azure Neural TTS (or LLM-based speech translation for nuanced context) B) Document Translation C) Vision OCR D) AI Search
13. Your TTS bot pronounces `"AI-103"` as `"ai one hundred three"` instead of `"A I one zero three"`. Fix? A) Wrap it in SSML `<say-as interpret-as="characters">` / `<sub alias="A I one zero three">AI-103</sub>` B) Set `temperature=0` C) Train Custom Speech D) Change `top_p`
14. A voice agent transcribes caller audio, sends it to an LLM, and speaks the answer, but caller PII (credit card numbers) is captured in logs. How do you protect it? A) Run PII detection/redaction on the transcript before logging and disable raw audio/content retention where required B) Log raw WAVs publicly C) Disable HTTPS D) Store keys in `.env`
15. How do you reason directly over non-speech audio cues (e.g., customer frustration/tone or background alarm sounds) in a multimodal workflow? A) Pass audio input to a multimodal audio-capable model (e.g., GPT-4o audio / Content Understanding audio analyzer) rather than text-only STT transcripts B) Strip audio to plain ASCII C) Use `analyze_sentiment` on empty text D) Run OCR

<details><summary><strong>Answer Key (Click to Expand)</strong></summary>
1. A | 2. A | 3. A | 4. A | 5. A | 6. A | 7. A | 8. A | 9. A | 10. A | 11. A | 12. A | 13. A | 14. A | 15. A
</details>

## 18. Official Microsoft References
- [Azure AI Speech Overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview)

## 19. Revision Summary
- **STT:** `recognize_once` (short), `start_continuous_recognition` (stream), **Batch** (recorded files), **Custom Speech + PhraseList** (jargon/noise).
- **TTS:** Neural voices + **SSML** for pronunciation/rate.
- **Voice Agents:** Cascaded (Custom Speech + text guardrails) vs. Native Voice/Realtime (low latency + barge-in + audio tone).
