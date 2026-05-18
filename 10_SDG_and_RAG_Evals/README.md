# Synthetic Data Generation & RAG Evals

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — generate a synthetic Q&A dataset from the MWFG factsheet, implement the four RAGAS-style metrics from scratch, and produce a scored eval report for the Module 03 RAG pipeline.

### 🚢 Ship
Find the lowest-scoring metric in your eval report and make one targeted improvement to the RAG pipeline (chunk size, retrieval k, prompt, or embedding model) to move that score up.

### 📤 Share
Present the before/after score comparison. What changed, and why did it help?

---

## What this is

Two related skills taught together: generating your own evaluation data when you don't have labeled examples, and scoring a RAG pipeline on the metrics that actually matter for retrieval quality.

> **Why this matters at Accenture:** Real engagements rarely come with labeled eval datasets. SDG lets you bootstrap a rigorous test suite from the documents you already have — before you've shipped anything to a client.

---

## Prerequisites

- Completed the Intro to RAG notebook — you have a working RAG pipeline to evaluate
- Completed the Vibe Check to LLM-as-Judge notebooks — you understand LLM-as-judge scoring

---

## Setup

```bash
pixi run notebook
# open 10_SDG_and_RAG_Evals/SDG_and_RAG_Evals.ipynb
```

---

## The four RAG metrics (implemented from scratch)

| Metric | What it measures | How |
|--------|-----------------|-----|
| **Faithfulness** | Does the answer only use info from the retrieved context? | LLM judge: "Is every claim in the answer supported by the context?" |
| **Answer Relevancy** | Does the answer actually address the question? | LLM judge: compare answer to question |
| **Context Precision** | Are the retrieved chunks relevant to the question? | LLM judge per chunk: relevant or not? |
| **Context Recall** | Did retrieval find all the chunks needed to answer? | LLM judge: what info is missing from retrieved chunks? |

---

## Data files

- `data/eval_dataset.jsonl` — generated synthetic Q&A pairs
- `data/eval_results.jsonl` — scored results per question per metric
