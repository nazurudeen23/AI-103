# Lab 12: GenAI & Agent Evaluation, Tracing, & Token Analytics

**Lab ID:** `LAB.12` | **Exam Objectives Covered:** `D1.3.01`–`D1.3.10`, `D1.4.06`, `D1.4.07`, `D1.4.09`, `D2.1.12`–`D2.1.17`, `D2.2.22`–`D2.2.24`, `D2.3.06`, `D2.3.08`–`D2.3.12`  
**Cost Protection:** Runs **100% locally (\$0)** simulating `azure-ai-evaluation` quality/groundedness gates and OpenTelemetry span latency/token analytics.

## 1. Lab Objective
Build a CI/CD evaluation gate (groundedness, tool-call accuracy, safety pass rate) and an OpenTelemetry-style latency/token breakdown analyzer.

## 2. Prerequisites
- [GenAI & Agent Evaluation](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/09-Evaluation/GenAI-and-Agent-Evaluation.md)
- [Observability & Tracing](file:///d:/research/AI-103/03-Domain-2-Generative-AI-and-Agents/10-Observability-and-Optimization/Observability-and-Tracing.md)

## 3. Architecture Diagram
```mermaid
flowchart LR
  Traces["Span Traces<br/>(Search, Tool, LLM)"] --> Analyzer["Latency & Token Analyzer"]
  Dataset["Golden Eval Set"] --> Gate["CI/CD Eval Gate<br/>(Groundedness >= 4.0)"]
```

## 4. Services Required
Local Mode: None (\$0). Production: `azure-ai-evaluation` + Azure Application Insights.

## 5. Setup & 6. Configuration
`pip install -r requirements.txt`

## 7. Complete Implementation & 8. Execution
```powershell
python -m unittest discover -s tests -v
python src/eval_and_trace.py
```

## 9. Expected Output
CI/CD gate passes when groundedness/tool accuracy meet thresholds; latency breakdown identifies bottleneck span.

## 10. Validation & 11. Negative Tests
Drops below threshold return `gate_passed=False`.

## 12. Troubleshooting & 13. Cleanup
No Azure resources created.

## 14. Exam Objectives Covered
`D2.1.12`–`D2.1.17`, `D2.2.22`–`D2.2.24`, `D2.3.08`–`D2.3.12`
