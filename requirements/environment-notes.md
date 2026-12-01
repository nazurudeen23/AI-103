# Development Environment Notes

**Last Inspected:** 2026-12-01

## Detected Local Tools

| Tool | Status | Detected Version / Path |
|---|---|---|
| **Python** | Installed | `Python 3.14.7` |
| **pip** | Installed | `C:\Users\mohamedn\AppData\Local\Python\bin\pip.exe` |
| **Azure CLI (`az`)** | Installed | `C:\Program Files\Microsoft SDKs\Azure\CLI2\wbin\az.cmd` |
| **Git** | Installed | `git version 2.55.0.windows.4` |
| **VS Code** | Installed | `C:\Users\mohamedn\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd` |

## Recommended Python Virtual Environment Setup

Create an isolated virtual environment inside the repository (do not commit `.venv` or `.env`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

## Core SDKs Used in AI-103 Labs (Installed in Lab 01)

- `azure-ai-projects` (Microsoft Foundry SDK)
- `azure-identity` (`DefaultAzureCredential` for keyless auth)
- `openai` (OpenAI-compatible client via `.get_openai_client()`)
- `azure-search-documents` (Azure AI Search)
- `azure-ai-documentintelligence` (Document Intelligence)
- `azure-cognitiveservices-speech` (Azure AI Speech)
- `python-dotenv` (Local `.env` management)

## Security & Cost Protection Rules

1. **Never hardcode secrets** (API keys, connection strings, tokens). Use `DefaultAzureCredential` / Managed Identity in Azure and `.env` (excluded via `.gitignore`) locally.
2. **No automatic billable resources:** Azure resources are never provisioned without your explicit approval. Labs include local-only/mocked modes where practical and explicit cleanup commands when cloud resources are used.
