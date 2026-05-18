# Advanced Retrieval: Hybrid Search, Re-ranking & Query Decomposition

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — implement BM25 keyword search, combine it with vector search using Reciprocal Rank Fusion, add a cross-encoder re-ranker, and implement HyDE query decomposition.

### 🚢 Ship
Run the eval dataset from the SDG & RAG Evals notebook against the improved pipeline. Measure the improvement in context precision from basic → hybrid → re-ranked.

### 📤 Share
One chart showing context precision at each stage (baseline, +BM25, +reranker, +HyDE). Which step gave the biggest jump?

---

## What this is

The basic ChromaDB RAG pipeline from the Intro to RAG notebook works. But it fails on keyword-heavy queries, over-retrieves noise, and can't handle indirect questions. This notebook adds three upgrades that production RAG systems always use.

> **Why this matters at Accenture:** Enterprise clients have heterogeneous documents — some dense with jargon and acronyms, some narrative. A single retrieval strategy won't work for all of them.

---

## Prerequisites

- Completed the Intro to RAG notebook — you have a working ChromaDB pipeline
- Completed the SDG & RAG Evals notebook — you have an eval dataset to measure improvement

---

## Setup

```bash
pixi run notebook
# open 11_Advanced_Retrieval/Advanced_Retrieval.ipynb
```

---

## The three upgrades

| Upgrade | What it fixes | Library |
|---------|-------------|---------|
| **BM25 hybrid search** | Dense embeddings miss exact keyword matches (acronyms, names, codes) | `rank-bm25` |
| **Cross-encoder re-ranking** | Top-k retrieval returns noise; re-ranking reorders by true relevance | `sentence-transformers` |
| **HyDE query decomposition** | Literal queries don't match document language; HyDE generates a hypothetical doc first | litellm |

---

## Key concept: Reciprocal Rank Fusion

RRF combines ranked lists from multiple retrievers without needing a score calibration:

```
RRF(d) = Σ 1 / (k + rank_i(d))   where k = 60
```

A document ranked #1 in BM25 and #3 in vector search scores higher than one ranked #2 in both — and a document that only appears in one list gets a lower fused score.
