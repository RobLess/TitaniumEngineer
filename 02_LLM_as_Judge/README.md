# Vibe Check to LLM-as-Judge

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all four notebooks end-to-end — vibe checks, the four judge flavors, classical metrics + cost tracking, and the Inspect AI port.

### 🚢 Ship
Design and implement a 5th judge flavor (see NB03 capstone challenge), both from scratch and as an Inspect `@scorer`, run on the full 80-question dataset across at least 2 models.

### 📤 Share
A short post with 3 things you learned and 3 things still confusing. Tag `#accenture-ai-bootcamp`.

---

## What this is

A progressive 4-notebook curriculum taking you from informal model testing ("vibe checks") all the way to a reproducible, production-grade eval pipeline. Built for Accenture teams who want to evaluate AI systems with the same rigor they bring to any other delivery.

> **Why this matters to you as an Accenture consultant:** Every AI solution you deliver needs to be measurable. You can't tell a client "it seems to work" — you need evidence. This curriculum gives you the tools to build that evidence.

---

## Prerequisites

- Python 3.11+ (installed via pixi — see root README)
- One LLM provider API key (OpenAI or Anthropic)
- Basic Python and familiarity with chat message format (`system`/`user`/`assistant`)

---

## Setup

From the repo root:

```bash
pixi run setup    # one-time: creates .venv and installs deps
pixi run notebook # launches Jupyter
```

Then open `02_LLM_as_Judge/00_Vibe_Check_and_Baseline.ipynb`.

---

## Notebook map

| # | Notebook | What you'll do | Time |
|---|----------|---------------|------|
| 00 | `00_Vibe_Check_and_Baseline.ipynb` | Run the ACME assistant on 2–3 models. Score 10 rows by hand. Feel the pain of manual eval. | ~20 min |
| 01 | `01_LLM_as_Judge_From_Scratch.ipynb` | Write 4 judge flavors yourself. Watch them disagree. Decide who's right. | ~30 min |
| 02 | `02_Beyond_Vibes.ipynb` | Add classical metrics, cost/latency tracking, judge bias detection, meta-prompting improvement loop. | ~40 min |
| 03 | `03_Productionizing_with_Inspect_AI.ipynb` | Expand to 80 test cases, port judges into Inspect AI scorers, run a real eval task. | ~30 min |

Warm-up (optional): `Intro_to_Evals.ipynb` — a standalone 15-minute walkthrough of all four judge flavors.

---

## The scenario: ACME Analytics Corp

A fictional consulting firm similar to Accenture. Their AI assistant answers questions from three categories:

| Type | Example | Best judge |
|------|---------|-----------|
| **Factual** | "What was ACME's 2025 revenue?" | Accuracy-with-reference, exact match |
| **Explanatory** | "Explain ACME's pricing model." | Semantic correctness, quality-with-CoT |
| **Advisory** | "Should ACME pursue government contracts?" | Quantitative vibes only |

Each judge flavor will clearly shine on one of these and clearly fail on another. That contrast is the lesson.

---

## The four judge flavors

| Flavor | What it measures | When to use |
|--------|-----------------|-------------|
| **Accuracy** | Does the answer match a reference answer? | Factual questions with a known correct answer |
| **Correctness** | Is the answer semantically right? | Explanatory questions without an exact reference |
| **Quality + CoT** | Is the response well-written and useful? | Any question — evaluates delivery, not just content |
| **Quantitative Vibes** | Multiple dimensions (clarity, coherence, tone) | Advisory/open-ended questions |

---

## Data files

- `data/acme_factsheet.md` — The fictional ACME company profile
- `data/seed_questions.jsonl` — 20 hand-authored questions (factual, explanatory, advisory)
- `data/nb00_runs.jsonl` — Pre-computed baseline runs (20 questions × 2 models)

---

