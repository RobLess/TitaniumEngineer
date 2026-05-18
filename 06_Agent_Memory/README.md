# Building Agent Memory From Scratch

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all 5 tasks and verify that long-term memory persists to `data/memory.json` across two separate notebook kernel restarts.

### 🚢 Ship
Add a privacy control — a `forget(key)` method that removes a specific fact from all memory stores simultaneously: the long-term JSON dict, the semantic ChromaDB collection, and the episodic ChromaDB collection.

### 📤 Share
Explain the tradeoff between episodic and semantic memory: when would you reach for each one?

---

## What this is

Agents without memory treat every conversation as the first. This module adds all five memory types to the `harness.py` Agent — using only Python data structures and ChromaDB. No LangGraph, no MemorySaver.

> **Why memory matters at Accenture:** A consulting AI assistant that forgets your name, your preferences, and the analysis you ran yesterday isn't useful. Memory is what turns a chatbot into an assistant.

---

## Prerequisites

- Completed the Agent Harness notebook — `harness.py` must be importable
- Completed the Intro to RAG notebook — ChromaDB concepts
- `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in `.env`

---

## Setup

```bash
pixi run notebook
# open 06_Agent_Memory/Agent_Memory.ipynb
```

---

## The five memory types

| Type | What it stores | Implementation |
|------|---------------|---------------|
| **Short-term** | Current conversation history | `self.history` + trimming |
| **Long-term** | Persistent key-value facts | `memory.json` (survives restarts) |
| **Semantic** | Meaning-searchable facts | ChromaDB vector collection |
| **Episodic** | Past (question, answer) pairs | ChromaDB, injected as few-shot |
| **Procedural** | System prompt improvements | Rewritten system prompt |

---

## Data files

- `data/memory.json` — long-term memory store (grows as the agent learns)

---

