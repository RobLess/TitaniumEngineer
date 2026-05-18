# OSS Models: Fine-Tuning & Inference

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — generate domain-specific training pairs from MWFG documents, fine-tune a small sentence-transformers embedding model on those pairs, and compare retrieval quality before vs. after.

### 🚢 Ship
Swap the fine-tuned model into the Module 03 RAG pipeline. Run the eval dataset from Module 10. Show the change in context precision.

### 📤 Share
When would you recommend fine-tuning an embedding model to an Accenture client vs. just using a larger off-the-shelf model?

---

## What this is

Off-the-shelf embedding models are trained on general text. MWFG has acronyms, internal terminology, and domain-specific language that a general model treats as noise. Fine-tuning teaches the model what matters in your specific domain — often with only a few hundred examples.

> **Why this matters at Accenture:** Fine-tuned embeddings for a client's proprietary terminology can dramatically improve RAG retrieval quality without increasing the inference cost per query.

---

## Prerequisites

- Completed the Intro to RAG notebook — you understand embeddings and ChromaDB
- Completed the SDG & RAG Evals notebook — you have metrics to measure improvement

---

## Setup

```bash
pixi run notebook
# open 14_OSS_Models/OSS_Models.ipynb
```

> **Note:** Fine-tuning runs on CPU for small models (~30 min for 10 epochs on a few hundred examples). GPU significantly speeds this up but is not required.

---

## What you'll fine-tune

A `sentence-transformers` bi-encoder model (`all-MiniLM-L6-v2` or similar) using **MultipleNegativesRankingLoss** — the standard loss for embedding fine-tuning where you have (question, positive passage) pairs.

Training data is generated from the MWFG factsheet using the SDG pattern from Module 10.

---

## Data files

- `data/training_pairs.jsonl` — generated (question, relevant_chunk) pairs
- `data/fine_tuned_model/` — saved model checkpoint
