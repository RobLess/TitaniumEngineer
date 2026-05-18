# Accenture Engagement Agent — Build From Scratch

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Run the demo app, then work through `Demo_Day_Build.ipynb` end-to-end — the LLM call, tool definitions, the agent loop, streaming, and the Streamlit wrapper.

### 🚢 Ship
Add a third tool to the agent (e.g. `list_risks()` that returns all active risks formatted as a markdown table) and re-run the demo to confirm it works.

### 📤 Share
Record a 2-minute Loom of your enhanced demo. What would you add next for a real engagement?

---

## What this is

A 5-minute end-to-end demo of a custom AI agent built with **no frameworks** — just a loop, two tools, and an LLM call. The demo showcases a consulting assistant grounded in a client engagement factsheet.

After watching the demo, `Demo_Day_Build.ipynb` walks through how every piece was built, one section at a time.

## The story

> You're on an Accenture engagement for MidWest Financial Group (MWFG). The team gets constant questions about the engagement — budget, risks, milestones, workstream status. Instead of digging through a 30-page deck, the AI assistant reads the factsheet and answers instantly.

## Running the demo

From the repo root:

```bash
pixi run demo
```

Or directly:

```bash
uv run streamlit run 01_Demo_Day/app.py
```

Then open [http://localhost:8501](http://localhost:8501).

**Try these prompts:**
- "What's the current status of the loan underwriting workstream?"
- "How much are we projected to underspend and by what percentage?"
- "What are our highest-severity risks right now?"
- "When does legal need to approve the call center project?"

## Running the build notebook

```bash
pixi run notebook
# open 01_Demo_Day/Demo_Day_Build.ipynb
```

Or with marimo:

```bash
pixi run marimo
# open 01_Demo_Day/Demo_Day_Build.py
```

## File structure

```
01_Demo_Day/
├── app.py               — Streamlit UI (the full demo)
├── agent.py             — The agent harness (~80 lines)
├── Demo_Day_Build.ipynb — Step-by-step build walkthrough
├── Demo_Day_Build.py    — Same, in marimo
├── README.md            — This file
└── data/
    └── accenture_factsheet.md  — The factsheet the agent reads
```

## The harness explained

`agent.py` contains one class: `Agent`. It has three things:

1. **A history list** — messages accumulate here as the conversation runs
2. **A tools dict** — maps tool names to `Tool` objects (name, schema, handler)
3. **A `run()` method** — the loop:
   - Call the LLM with the current history + tool schemas
   - Stream tokens to the UI
   - If the LLM called a tool: execute it, append the result, loop again
   - If no tool calls: we're done

That's it. No LangChain, no LangGraph, no Pydantic AI. Just Python.

