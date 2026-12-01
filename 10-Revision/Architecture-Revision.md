# AI-103 Architecture Revision Patterns

## 1. Zero-Trust Enterprise RAG + Agent Architecture
```mermaid
flowchart LR
  User["Entra ID User"] --> APIM["APIM AI Gateway<br/>(Rate Limit + Failover)"]
  APIM --> ACA["Container Apps<br/>(Managed Identity)"]
  ACA -->|Private Endpoint| Foundry["Microsoft Foundry<br/>(disableLocalAuth=true)"]
  ACA -->|Private Endpoint + ACL Filter| Search["Azure AI Search<br/>(Hybrid + Semantic)"]
  Foundry --> AppIns["App Insights (OTel) +<br/>Continuous Evals"]
```

## 2. Multimodal Information Extraction Pipeline
```mermaid
flowchart LR
  Media["PDF / PNG / MP3 / MP4"] --> CU["Content Understanding /<br/>Document Intelligence"]
  CU --> MD["Heading/Table Markdown -> AI Search"]
  CU --> JSON["Compact JSON -> Rules Engine / Agent"]
```
