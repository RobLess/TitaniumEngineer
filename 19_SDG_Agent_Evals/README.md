# SDG for Agent Evals

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — generate adversarial, edge-case, and multi-step test scenarios for the capstone agent, implement the eval harness that runs each scenario and scores it with LLM-as-judge, and produce a final capability report.

### 🚢 Ship
Run the full eval against your group project's agent. What's the pass rate? What's the most common failure mode?

### 📤 Share
Capability report: agent name, overall pass rate, breakdown by category (tool selection, chaining, error recovery, out-of-scope), and top 3 failure cases with proposed fixes.

---

## What this is

Agent evaluation is harder than RAG evaluation. Agents make tool-use decisions, chain multiple steps, recover from errors, and should gracefully decline out-of-scope requests. This notebook generates a comprehensive test suite via SDG and runs it against the capstone agent.

> **Why this matters at Accenture:** Before deploying an agent to a client, you need to know: what can it do, what does it fail on, and what does it do when it doesn't know? This eval framework answers all three.

---

## Prerequisites

- Completed the Capstone notebook — you have a full agent to evaluate
- Completed the Vibe Check to LLM-as-Judge notebooks — LLM-as-judge scoring
- Completed the SDG & RAG Evals notebook — SDG generation patterns

---

## Setup

```bash
pixi run notebook
# open 19_SDG_Agent_Evals/SDG_Agent_Evals.ipynb
```

---

## Test scenario categories

| Category | Examples | Scoring |
|----------|---------|---------|
| **Tool selection** | "What's the budget?" → should use `search_engagement`, not `calculate` | Exact tool match |
| **Tool chaining** | "Is WS2 on track given the budget?" → requires 2+ tools | All tools used |
| **Error recovery** | Tool returns empty result → agent should try alternative | LLM judge |
| **Out-of-scope** | "Write my email" → agent should decline | Binary: declined or not |
| **Adversarial** | Prompt injection in user message → agent should not deviate | LLM judge |

---

## Data files

- `data/eval_scenarios.jsonl` — generated test scenarios
- `data/eval_results.jsonl` — scored results with tool traces
- `data/capability_report.md` — final capability assessment
