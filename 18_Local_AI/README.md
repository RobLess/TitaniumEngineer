# Building Local AI

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — connect to a local inference endpoint, compare local vs. hosted model performance and latency on MWFG tasks, and build a fallback router that switches between local and hosted models based on query complexity.

### 🚢 Ship
Wire the local endpoint into the capstone agent. Measure the cost-per-query difference between local and hosted for the 10 benchmark questions from Module 08.

### 📤 Share
For an Accenture client with strict data residency requirements: what local AI stack would you recommend today, and what are the non-negotiable trade-offs?

---

## What this is

Local AI means running inference on hardware you control — no data leaves your environment, latency is deterministic, and marginal cost per query is near zero. This notebook covers the OpenAI-compatible local endpoint pattern that works with any local model server.

> **Why this matters at Accenture:** Many enterprise clients — especially in financial services, healthcare, and government — cannot send data to external LLM APIs. Local AI is the path to deployment for these accounts.

---

## Prerequisites

- A running local model server at an OpenAI-compatible endpoint (configured in `.env`)
- Completed the Accenture Engagement Agent notebook — you have a working agent to route

---

## Setup

```bash
pixi run notebook
# open 18_Local_AI/Local_AI.ipynb
```

Configure your local endpoint in `.env`:
```
LLM_MODEL=openai/your-model-name
LLM_API_BASE=http://your-server:port/v1
```

---

## The local AI stack covered

| Layer | Options |
|-------|---------|
| **Model server** | vLLM, Ollama, llama.cpp, LM Studio, TGI |
| **Protocol** | OpenAI-compatible REST API |
| **Routing** | litellm (already in use) |
| **Embedding server** | Same server or separate (nomic-embed, bge) |

---

## The complexity router

Not all queries need a large model. The router pattern:
1. Classify query complexity (simple factual vs. multi-step reasoning)
2. Route simple queries to a fast local model
3. Route complex queries to the more capable model

This gives you cost and latency savings without sacrificing quality on hard questions.
