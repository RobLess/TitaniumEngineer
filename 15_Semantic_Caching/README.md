# Semantic Caching

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — implement a semantic cache backed by ChromaDB, wrap it around the MWFG agent's LLM calls, measure hit rate and latency improvement on a set of repeated and near-duplicate queries.

### 🚢 Ship
Add TTL-based expiration: cache entries older than N hours are excluded from lookup. Show how hit rate changes as TTL shrinks.

### 📤 Share
For which MWFG use cases would you recommend semantic caching to the client team? For which would you not?

---

## What this is

LLM calls are slow and expensive. If someone asks "What's the budget status?" and someone else asks "What's our current spend against budget?" — that's semantically the same question. A semantic cache answers the second query instantly by returning the cached response from the first.

> **Why this matters at Accenture:** In a multi-user engagement assistant, the same 20 questions get asked repeatedly throughout a day. A semantic cache can cut LLM costs by 60–80% on production usage.

---

## Prerequisites

- Completed the Intro to RAG notebook — you understand ChromaDB and embeddings
- Completed the Accenture Engagement Agent notebook — you have an agent to cache

---

## Setup

```bash
pixi run notebook
# open 15_Semantic_Caching/Semantic_Caching.ipynb
```

---

## How semantic caching works

```
User query → embed → search cache
    ├── similarity > threshold → return cached response (FAST)
    └── miss → call LLM → store response in cache → return
```

The similarity threshold controls the tradeoff between:
- **Too high (0.99):** Only exact matches hit — almost no savings
- **Too low (0.80):** Different questions get same answer — hallucinations

---

## Data files

- `data/cache.json` — persistent cache store (embedded responses + answers)
