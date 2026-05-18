# Building an Agent using DeepAgents

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete both activities — the MWFG Research Agent that plans and summarizes a multi-step analysis, and the Engagement Advisor with coordinator + specialist subagents.

### 🚢 Ship
Add a third specialist subagent (Timeline Analyst) that extracts and assesses upcoming milestones from the engagement documents.

### 📤 Share
Architecture diagram showing the coordinator → subagent flow for the engagement health check report.

---

## What this is

An introduction to the [DeepAgents](https://github.com/youyo/deepagents) framework — a production-ready agent toolkit that adds planning, subagent delegation, file system context, and composable skills on top of an LLM. You'll use it to build an MWFG Engagement Research Agent that can plan multi-step analyses and produce structured reports.

> **Why this matters:** The custom harness from the first notebook is great for understanding the fundamentals. DeepAgents shows you what a framework buys you when your agent needs to do more than one or two tool calls — planning, task decomposition, delegation to specialized subagents, and persistent skill libraries.

---

## Prerequisites

- Completed the Accenture Engagement Agent notebook — you understand the basic agent loop
- Completed the Intro to RAG notebook — you understand document retrieval
- `ANTHROPIC_API_KEY` in `.env` (DeepAgents module uses Claude; avoids OpenAI SDK version conflicts)

---

## Setup

From the repo root:

```bash
pixi run setup    # installs all deps including deepagents
pixi run notebook # launch Jupyter
```

Then open `04_Deep_Agents/Deep_Agents.ipynb`.

---

## What you'll build

**Activity 1 — MWFG Research Agent:** An agent that reads the engagement documents, plans a multi-step research task, and produces a structured summary saved to `data/report.md`.

**Activity 2 — MWFG Engagement Advisor:** A coordinator agent with two specialist subagents (Risk Analyst, Budget Analyst) that produce a structured "engagement health check" briefing.

---

## Framework comparison

| | Custom harness (from the first notebook) | DeepAgents |
|-|---------------------------|-----------|
| Lines of agent code | ~80 | ~20 (framework handles the rest) |
| Planning | Manual (prompt engineering) | Built-in task decomposition |
| File context | Manual | Automatic directory scanning |
| Subagents | Manual orchestration | First-class delegation |
| Skills | Custom Tool dataclass | Composable skill library |
| Best for | Teaching, understanding internals | Production agents |

---

