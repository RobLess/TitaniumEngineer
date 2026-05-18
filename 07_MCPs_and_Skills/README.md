# MCPs vs Agent Skills

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — load skills from a directory, read and test the MCP server functions, then run an agent that uses both inline skills and MCP tools in a single conversation.

### 🚢 Ship
Write a new skill `engagement_timeline.py` that parses upcoming milestones from the factsheet and returns them sorted by date. Follow the `SKILL_META` + `run()` format so it auto-loads.

### 📤 Share
Decision matrix: given the 5 example tool types from Activity #2, argue which belong as skills vs MCP tools and why. What's the general rule for Accenture enterprise deployments?

---

## What this is

Two ways to give an agent capabilities: inline skills (Python functions in the agent's codebase) and MCP tools (external servers exposing tools via the Model Context Protocol). You'll understand when to use each and build a working MCP server for the MWFG engagement.

> **Why this matters at Accenture:** Enterprise AI deployments often have tools that need to be shared across multiple agents, teams, or even programming languages. MCP makes that possible without tight coupling.

---

## Prerequisites

- Completed the Agent Harness notebook — `harness.py` must be importable
- `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in `.env`

---

## Setup

```bash
pixi run notebook
# open 07_MCPs_and_Skills/MCPs_and_Skills.ipynb
```

To run the MCP server standalone:

```bash
# From the repo root
uv run python 07_MCPs_and_Skills/mcp_server.py
```

---

## Skills vs MCPs — the one-line version

**Skills** = Python functions you define next to your agent.  
**MCP tools** = capabilities exposed by an external server your agent connects to.

| | Skills | MCP |
|-|--------|-----|
| Location | In your code | External process |
| Reusable across agents | No (copy-paste) | Yes |
| Language | Python only | Any language |
| Setup | Zero | Start a server |
| Best for | Agent-specific logic | Shared infrastructure |

---

## File structure

```
07_MCPs_and_Skills/
├── skills/
│   ├── search_engagement.py  — searches the factsheet (SKILL_META + run())
│   └── calculate.py          — safe numeric evaluator (SKILL_META + run())
├── mcp_server.py             — MWFG MCP server (FastMCP)
├── MCPs_and_Skills.ipynb     — the main notebook
└── README.md
```

### Skill file format

Each skill file exports:
- `SKILL_META` dict — name, description, version, parameters (JSON Schema)
- `run(**kwargs)` function — the implementation

The agent loader in the notebook auto-discovers all `*.py` files in `skills/` and registers them as tools.

---

