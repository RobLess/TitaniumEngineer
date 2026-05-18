# Prompt Optimization

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — define a prompt signature, implement Bootstrap Few-Shot optimization using LLM-as-judge scoring, and run the optimizer on the MWFG RAG agent's system prompt.

### 🚢 Ship
Run the optimizer for 3 rounds on the "answer from factsheet" task. Show the before/after system prompts and the score delta.

### 📤 Share
In two paragraphs: where does automated prompt optimization beat manual iteration, and where does it still need human judgment?

---

## What this is

Systematic prompt optimization — building the ideas behind DSPy from scratch. Instead of manually tuning prompts until they feel right, you'll define a metric, bootstrap examples, and run a loop that objectively improves prompts against real data.

> **Why this matters at Accenture:** You can't manually tune prompts for 50 different use cases across a client engagement. Systematic optimization gives you a repeatable process — and evidence that the prompt is better, not just different.

---

## Prerequisites

- Completed the Vibe Check to LLM-as-Judge notebooks — you understand LLM-as-judge metrics
- Completed the SDG & RAG Evals notebook — you have eval data to optimize against

---

## Setup

```bash
pixi run notebook
# open 13_Prompt_Optimization/Prompt_Optimization.ipynb
```

---

## The optimization loop (DSPy concepts, from scratch)

| Concept | What it is | Our implementation |
|---------|-----------|-------------------|
| **Signature** | Input → output specification for a prompt | Python dataclass |
| **Metric** | A function that scores (input, output) → float | LLM-as-judge from Module 02 |
| **Bootstrapper** | Generates few-shot examples from training data | LLM generates + metric filters |
| **Optimizer** | Finds the prompt + examples that maximize metric | Beam search over candidates |

---

## Data files

- `data/optimized_prompts.json` — saved prompt candidates and their scores
