# Intro to RAG

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks and run the full RAG pipeline on the provided engagement documents — chunking, embedding, ChromaDB storage, retrieval, and grounded generation.

### 🚢 Ship
Add a new document to `data/` and extend the pipeline to query across all documents simultaneously. Confirm the agent answers from the new source.

### 📤 Share
Explain RAG to someone unfamiliar with AI: what problem does it solve, and what are its limits?

---

## What this is

A hands-on introduction to Retrieval-Augmented Generation (RAG) — the technique behind most enterprise AI deployments. You'll build a complete RAG pipeline from scratch: document loading, chunking, embedding, vector search, and grounded generation.

> **Why RAG matters at Accenture:** LLMs are powerful but they don't know your client's data. RAG is the bridge — it lets you ground LLM responses in documents the model has never seen, without fine-tuning. This is the foundation of virtually every enterprise AI use case: client Q&A, document analysis, knowledge base assistants.

---

## Prerequisites

- Completed the Accenture Engagement Agent notebook — you've already seen RAG in action in the consulting assistant
- Python 3.11+ (installed via pixi — see root README)
- One LLM provider API key (OpenAI or Anthropic)

---

## Setup

From the repo root:

```bash
pixi run setup    # one-time: creates .venv and installs deps
pixi run notebook # launches Jupyter
```

Then open `03_Intro_to_RAG/Intro_to_RAG.ipynb`.

---

## What you'll build

A RAG pipeline that answers questions about Accenture client engagements using:

- **ChromaDB** — local vector database (no server required)
- **LiteLLM** — unified API for embeddings + generation
- **Python only** — no LangChain, no abstractions

---

## Notebook outline

| Task | What you'll do |
|------|---------------|
| **Task 1** | Understand RAG: the retrieval gap problem |
| **Task 2** | Load and chunk documents from `data/` |
| **Task 3** | Embed chunks and store in ChromaDB |
| **Task 4** | Retrieval — embed a query and find the top-k matching chunks |
| **Task 5** | Generation — build a grounded prompt and call the LLM |
| **Task 6** | The full pipeline in ~30 lines |
| **Activity** | Experiment: change chunk size, change k, observe what breaks |

---

## Data files

- `data/accenture_factsheet.md` — The MWFG engagement factsheet (shared with the Accenture Engagement Agent)
- `data/ai_strategy_brief.md` — A fictional AI strategy briefing document
- `data/engagement_faq.md` — Common questions and answers about the engagement

---

## Key concepts

**Why not just put everything in the context window?**
Context windows are limited and expensive. A real client has thousands of documents. RAG lets you retrieve only what's relevant to the current question.

**What is an embedding?**
A vector (list of numbers) that captures the *meaning* of text. Similar texts produce similar vectors. We use this to find relevant chunks.

**What is ChromaDB?**
A lightweight vector database that runs locally in memory or on disk. No server needed — perfect for learning and prototyping.

---

