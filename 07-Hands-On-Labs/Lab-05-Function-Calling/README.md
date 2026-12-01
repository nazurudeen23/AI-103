# Lab 05: Function Calling & Tool Schema Validation

**Lab ID:** `LAB.05` | **Exam Objectives Covered:** `D1.1.13`, `D2.1.10`, `D2.2.06`, `D2.2.07`, `D2.2.11`, `D2.2.14`, `D2.2.15`  
**Cost Protection:** Runs **100% locally (\$0)** with JSON Schema tool validation, bounded tool dispatch, and structured error recovery.

## 1. Lab Objective
Implement a tool-calling dispatcher with strict argument validation, unknown-tool blocking, and graceful error recovery.

## 2. Prerequisites
- [Function Calling & Tools](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/06-Function-and-Tool-Calling/Function-Calling-and-Tools.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Call["Model tool_call JSON"] --> Val["Schema & Allowlist Validator"]
  Val -->|Valid| Exec["Execute Python Tool"]
  Val -->|Invalid| Err["Structured JSON Error -> Model"]
```

## 4. Services Required
Local Mode: None (\$0). Production: Microsoft Foundry Agent Service / OpenAI tool calling.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/tool_dispatcher.py
```

## 9. Expected Output
`{"order_id": 1042, "status": "shipped"}` and structured error for invalid tool/args.

## 10. Validation & 11. Negative Tests
Unknown tool names and non-integer `order_id` return structured error payloads without crashing.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D2.2.06`, `D2.2.07`, `D2.2.14`, `D2.2.15`
