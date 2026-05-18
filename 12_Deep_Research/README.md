# Deep Research Agent

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — implement the iterative research loop with LangGraph, wire in the MWFG RAG pipeline as the retrieval tool, and produce a structured deep research report on a complex engagement question.

### 🚢 Ship
Add a "confidence score" to the agent's state. The loop should continue until confidence ≥ 0.8 or the iteration limit is reached. Show how confidence evolves across iterations.

### 📤 Share
The full research trace for: *"What are the key risks to WS2 launch, and what would it take to unblock them by Q1 2026?"* How many iterations did it take?

---

## What this is

A deep research agent does what a junior consultant does: it plans a research approach, retrieves evidence, synthesizes findings, identifies gaps, and loops until the question is answered well — not just answered.

> **Why this matters at Accenture:** Strategy questions can't be answered in one retrieval pass. "What should the MWFG board do about WS2?" requires synthesizing risk data, budget constraints, legal blockers, and timeline pressure. Deep research automates that synthesis loop.

---

## Prerequisites

- Completed the Intro to RAG notebook — RAG pipeline provides the retrieval tool
- Completed the Multi-Agent Systems notebook — LangGraph state machines

---

## Setup

```bash
pixi run notebook
# open 12_Deep_Research/Deep_Research.ipynb
```

---

## The research loop

```
PLAN → RETRIEVE → SYNTHESIZE → REFLECT → (loop or DONE)
```

Each iteration:
1. **Plan** — decide what to search for next
2. **Retrieve** — run RAG search on the planned query
3. **Synthesize** — incorporate new evidence into the running answer
4. **Reflect** — evaluate: is the answer complete? what's still missing?
5. **Loop or done** — if gaps remain and iterations < max, loop; otherwise finalize

---

## Data files

- `data/research_reports/` — saved research reports in markdown
