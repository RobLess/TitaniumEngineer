<p align = "center" draggable="false" ><img src="images/Titanium Engineer Training (Accenture).png" 
     width="1200px"
     height="auto"/>
</p>

Welcome to the Accenture Titanium Engineer Program, powered by AI Aspire and AI Makerspace!

# 🛣️ Getting Started
To prepare for our kickoff, please review the [Titanium Training Program overview](https://corporate.aiaspire.ai/accenture/titanium_cohort_1) [password: `titanium`]. The most important items are:

1. 🧑‍💻 Set up your [Interactive Development Environment Setup](https://corporate.aiaspire.ai/accenture/titanium_cohort_1#setup)
2. 🧑‍💻 Complete [The AI Engineer Challenge](https://aimakerspace.io/aie-challenge)
3. 🌡️ Fill out your [starting self-assessment](https://forms.gle/8xgvvdunpfjCEXi68)
4. 📊 Complete your [baseline skills assessment](https://skills.workera.ai/app/sso/auth/signin/accenture-v2)
5. 1️⃣ On Day 1 of class, complete the initial repository setup [below](#-initial-setup).

## 🧑‍💻 Initial Setup
<details>
<summary> Walkthrough 👇 </summary>
     
All modules share a single environment managed by [pixi](https://pixi.sh) + [uv](https://docs.astral.sh/uv/).

### 1. Install pixi (one-time)

```bash
curl -fsSL https://pixi.sh/install.sh | bash
# restart your shell, or: source ~/.bashrc
```

### 2. Install the environment (one-time)

```bash
# from the repo root (accenture_evals/)
pixi run setup
```

This creates a `.venv` with all dependencies for all eight modules.

### 3. Configure your API key

```bash
cp .env.template .env
# edit .env — add your OPENAI_API_KEY or ANTHROPIC_API_KEY
```

### 4. Launch Jupyter

```bash
pixi run notebook
```

Open `http://localhost:8888`, navigate to a module folder, and open the notebook.
Select the `.venv` kernel when prompted.

### Running the demo

```bash
pixi run demo
```

Opens the Accenture Consulting Assistant at `http://localhost:8501`.

### Running with marimo (optional)

```bash
pixi run marimo
```

Each module has a `.py` marimo version alongside the Jupyter `.ipynb`.

---

## Manual setup (without pixi)

If you prefer plain uv:

```bash
uv venv
uv sync
uv run jupyter lab
```

---

## What you need

- Python 3.11+ (managed by pixi)
- One LLM provider API key — **OpenAI or Anthropic** is sufficient
- No GPU, no Docker, no local model server required
</details>

## 📜 Curriculum Overview

A hands-on curriculum covering the fundamentals of building, evaluating, and deploying AI systems — designed for Accenture teams.

| Module | Day | Folder | What you'll do |
|---|-----|--------|---------------|
| 01 | 1 | [`01_Demo_Day/`](01_Demo_Day/) | Build and run a minimal agent from scratch. No frameworks — a loop, two tools, and an LLM. |
| 02 | 1 | [`02_LLM_as_Judge/`](02_LLM_as_Judge/) | Build LLM evaluation pipelines from vibe checks all the way to Inspect AI. |
| 03 | 1 | [`03_Intro_to_RAG/`](03_Intro_to_RAG/) | Build a complete RAG pipeline: chunking, embeddings, ChromaDB search, grounded generation. |
| 04 | 2 | [`04_Deep_Agents/`](04_Deep_Agents/) | Use the DeepAgents framework to build a planning, delegating, multi-agent research system. |
| 05 | 2 | [`05_Agent_Harness/`](05_Agent_Harness/) | Strip the harness back to first principles. Build `harness.py` — the reusable base for the Day 2 modules. |
| 06 | 2 | [`06_Agent_Memory/`](06_Agent_Memory/) | Add all 5 memory types (short, long, semantic, episodic, procedural) to the harness. |
| 07 | 2 | [`07_MCPs_and_Skills/`](07_MCPs_and_Skills/) | Build an MCP server, compare it to inline skills, and connect both to one agent. |
| 08 | 2 | [`08_Capstone_Deep_Agent/`](08_Capstone_Deep_Agent/) | Combine everything: RAG + memory + skills + MCP in a Streamlit UI. Eval the result. |
| 09 | 3 | [`09_Multi_Agent_Systems/`](09_Multi_Agent_Systems/) | Build sequential, parallel fan-out, and hierarchical multi-agent patterns using LangGraph. |
| 10 | 3 | [`10_SDG_and_RAG_Evals/`](10_SDG_and_RAG_Evals/) | Generate synthetic evaluation datasets and measure RAG quality with four RAGAS-style metrics. |
| 11 | 3 | [`11_Advanced_Retrieval/`](11_Advanced_Retrieval/) | Go beyond dense retrieval: BM25, Reciprocal Rank Fusion, cross-encoder re-ranking, and HyDE. |
| 12 | 3 | [`12_Deep_Research/`](12_Deep_Research/) | Build a multi-iteration research agent: Plan → Retrieve → Synthesize → Reflect → Repeat. |
| 13 | 4 | [`13_Prompt_Optimization/`](13_Prompt_Optimization/) | Implement DSPy-style prompt optimization from scratch: signatures, metrics, and few-shot bootstrap. |
| 14 | 4 | [`14_OSS_Models/`](14_OSS_Models/) | Fine-tune a sentence-transformers embedding model on MWFG-specific data and measure retrieval improvement. |
| 15 | 4 | [`15_Semantic_Caching/`](15_Semantic_Caching/) | Build a ChromaDB-backed semantic cache with TTL expiration to reduce LLM call latency and cost. |
| 16 | 4 | [`16_Guardrails/`](16_Guardrails/) | Build input and output guardrails from scratch: topic relevance, PII detection, hallucination check. |
| 17 | 5 | [`17_Spec_Driven_Development/`](17_Spec_Driven_Development/) | Write specs, let an agent implement them, run tests, and loop until all acceptance criteria pass. |
| 18 | 5 | [`18_Local_AI/`](18_Local_AI/) | Route queries by complexity to local endpoints, benchmark latency, and audit for data sovereignty. |
| 19 | 5 | [`19_SDG_Agent_Evals/`](19_SDG_Agent_Evals/) | Generate adversarial scenarios across 5 capability dimensions and produce a capability report card. |

## ℹ️ Curriculum Details

<details>
<summary> By Module 👇 </summary>

### Accenture Engagement Agent — Build From Scratch

A 5-minute end-to-end Streamlit demo of a consulting AI agent. After the demo, `Demo_Day_Build.ipynb` walks through how every piece was built — the LLM call, tool definitions, the agent loop, streaming, and the Streamlit wrapper.

→ See [`01_Demo_Day/README.md`](01_Demo_Day/README.md)

### Vibe Check to LLM-as-Judge

Four notebooks taking you from informal model testing to a reproducible eval pipeline using four judge flavors and Inspect AI.

→ See [`02_LLM_as_Judge/README.md`](02_LLM_as_Judge/README.md)

### Intro to RAG

Build a RAG pipeline from scratch: document loading, chunking, embedding, ChromaDB vector search, and grounded generation — no LangChain required.

→ See [`03_Intro_to_RAG/README.md`](03_Intro_to_RAG/README.md)

### Building an Agent using DeepAgents

Use the DeepAgents framework to build a planning, multi-agent research system. An MWFG Research Agent that decomposes complex tasks and delegates to specialist subagents.

→ See [`04_Deep_Agents/README.md`](04_Deep_Agents/README.md)

### Agent Harness From Scratch

Strip the demo harness back to first principles. Build `harness.py` — the clean, reusable base for the memory, skills, and capstone notebooks.

→ See [`05_Agent_Harness/README.md`](05_Agent_Harness/README.md)

### Agent Memory From Scratch

Add all five memory types — short-term, long-term (JSON), semantic (ChromaDB), episodic (few-shot), and procedural (self-improving prompt) — to the custom harness.

→ See [`06_Agent_Memory/README.md`](06_Agent_Memory/README.md)

### MCPs vs Agent Skills

Understand MCP (Model Context Protocol), build a real MCP server for MWFG engagement data, and connect it alongside inline skills in one agent.

→ See [`07_MCPs_and_Skills/README.md`](07_MCPs_and_Skills/README.md)

### Capstone: MWFG Engagement Intelligence Agent

Everything combined: RAG over the engagement corpus, persistent memory, auto-loaded skills, MCP server tools, and a full Streamlit UI. Closes the loop with a formal agent evaluation using the LLM-as-Judge evaluation pattern.

```bash
pixi run capstone
```

→ See [`08_Capstone_Deep_Agent/README.md`](08_Capstone_Deep_Agent/README.md)

### Multi-Agent Systems

Build the core multi-agent coordination patterns from scratch using LangGraph: sequential pipelines, parallel fan-out with specialist subagents, and conditional routing. No magic — just TypedDict state, nodes, and edges.

→ See [`09_Multi_Agent_Systems/README.md`](09_Multi_Agent_Systems/README.md)

### SDG and RAG Evals

Use synthetic data generation to create evaluation datasets, then measure RAG quality using four RAGAS-inspired metrics (faithfulness, answer relevancy, context precision, context recall) — all implemented without the ragas library.

→ See [`10_SDG_and_RAG_Evals/README.md`](10_SDG_and_RAG_Evals/README.md)

### Advanced Retrieval

Go beyond dense vector search: BM25 keyword retrieval, Reciprocal Rank Fusion to combine multiple ranked lists, cross-encoder re-ranking for precision, and HyDE (Hypothetical Document Embeddings) for query expansion.

→ See [`11_Advanced_Retrieval/README.md`](11_Advanced_Retrieval/README.md)

### Deep Research Agent

Build a multi-iteration research loop using LangGraph: the agent plans a search query, retrieves evidence, synthesizes a running answer, reflects on gaps, and loops until confidence is high enough.

→ See [`12_Deep_Research/README.md`](12_Deep_Research/README.md)

### Prompt Optimization

Implement DSPy-style systematic prompt optimization from scratch: a Signature dataclass, an LLM-as-judge metric, bootstrap few-shot generation, and a beam search optimizer that hill-climbs on the metric.

→ See [`13_Prompt_Optimization/README.md`](13_Prompt_Optimization/README.md)

### OSS Models: Fine-Tuning and Inference

Generate domain-specific training pairs using SDG, fine-tune a sentence-transformers bi-encoder on MWFG terminology, and measure before/after retrieval quality improvement.

→ See [`14_OSS_Models/README.md`](14_OSS_Models/README.md)

### Semantic Caching

Build a ChromaDB-backed semantic cache that answers repeated or paraphrased queries instantly — no LLM call needed. Includes TTL expiration, threshold sensitivity analysis, and cache analytics.

→ See [`15_Semantic_Caching/README.md`](15_Semantic_Caching/README.md)

### Guardrails for Agent Safety

Build four guardrails from scratch: topic relevance classification, regex PII detection and redaction, hallucination checking, and length enforcement — wired together in a GuardrailStack that wraps any agent.

→ See [`16_Guardrails/README.md`](16_Guardrails/README.md)

### Spec-Driven Development and Ralph Loops

Write a precise spec (user story + acceptance criteria), let an LLM agent implement the function, run a test suite, feed failures back to the agent, and loop until all tests pass.

→ See [`17_Spec_Driven_Development/README.md`](17_Spec_Driven_Development/README.md)

### Local AI: Running Models On-Premises

Route queries by complexity to a local OpenAI-compatible endpoint (Nemotron, Ollama, LM Studio), benchmark latency versus cloud, and audit that no data leaves the local network.

→ See [`18_Local_AI/README.md`](18_Local_AI/README.md)

### SDG and Agent Evals: Capability Reports

Generate adversarial, edge-case, and out-of-scope test scenarios across five capability dimensions, run an automated eval harness against your agent, and produce a capability report card that identifies failure modes before the final demo.

→ See [`19_SDG_Agent_Evals/README.md`](19_SDG_Agent_Evals/README.md)

</details>

## 🧑‍🤝‍🧑 Your Support Team

- [Dr. Greg Loughnane, Ph.D](https://www.linkedin.com/in/gregloughnane/), Owner/CEO @ AI Makerspace
- [Mr. Chris Brousseau](https://www.linkedin.com/in/chris-brousseau/), VP of AI @ [VEOX](https://veox.ai/), AI Makerspace-Certified Consultant
- [Jacob Kilpatrick](https://www.linkedin.com/in/jacobkilpatrickai/), Course Operations Lead @ AI Makerspace
- [Xin Ye](https://www.linkedin.com/in/xinye3/), AI Engineer @ AI Aspire
- [Todd Deshane](https://www.linkedin.com/in/toddllm/), Senior Software Engineer @ IBM Research, AI Makerspace-Certified Consultant
