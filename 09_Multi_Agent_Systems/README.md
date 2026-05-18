# Multi-Agent Systems with LangGraph

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — a simple sequential pipeline, a parallel fan-out pattern, then a full coordinator + specialist subagent system that generates an MWFG engagement health check report.

### 🚢 Ship
Add a "Recommendations Analyst" subagent to the coordinator. It should read the risk and budget outputs and produce three concrete recommendations ranked by impact.

### 📤 Share
Architecture diagram of your multi-agent graph — nodes, edges, and what state flows between them.

---

## What this is

An introduction to multi-agent design patterns using **LangGraph** — the graph-based agent orchestration framework from LangChain. Instead of one agent doing everything, you'll compose networks of specialized agents that each do one thing well.

> **Why multi-agent at Accenture:** Complex consulting deliverables (strategy briefs, risk registers, engagement health checks) have a natural decomposition — a risk analyst thinks differently from a budget analyst. Multi-agent systems let you encode that specialization.

---

## Prerequisites

- Completed the Accenture Engagement Agent notebook — you understand the basic agent loop
- Completed the Building an Agent using DeepAgents notebook — you've seen coordinator patterns

---

## Setup

```bash
pixi run notebook
# open 09_Multi_Agent_Systems/Multi_Agent_Systems.ipynb
```

---

## Design patterns covered

| Pattern | When to use |
|---------|------------|
| **Sequential** | Each agent's output is the next agent's input (pipeline) |
| **Parallel** | Multiple agents work simultaneously; results are merged |
| **Hierarchical** | A coordinator routes tasks to specialist subagents |
| **Iterative** | An agent loops until a quality threshold is met |

---

## What you'll build

**MWFG Engagement Health Check Generator** — a coordinator that delegates to three specialists:
- **Risk Analyst** — reviews active risks and severity
- **Budget Analyst** — checks spend rate and projected variance
- **Timeline Analyst** — assesses upcoming milestones

Results are merged into a structured markdown report saved to `data/health_check.md`.

---

## Key LangGraph concepts

- `StateGraph` — a directed graph where nodes are agent steps
- `TypedDict` state — the shared memory that flows between nodes
- `END` — the terminal node that exits the graph
- `.compile()` — converts the graph definition into an executable runnable
