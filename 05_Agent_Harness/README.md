# Building an Agent Harness From Scratch

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete the notebook and verify `harness.py` imports cleanly from a scratch cell — the `Agent` and `Tool` classes should be ready for the Day 2 notebooks to use.

### 🚢 Ship
Add a `max_tokens` parameter to the `Agent` class so callers can cap response length per call.

### 📤 Share
In one paragraph, explain to a colleague why having both `.chat()` and `.stream()` is better than only `.stream()`.

---

## What this is

We revisit the agent harness — but this time, we strip it down to the minimum and build it back up one concept at a time. The goal is `harness.py`: a clean ~100-line file that all subsequent Day 2 modules import.

> **Why revisit?** The `agent.py` from the Accenture Engagement Agent notebook was built around the Streamlit demo and has streaming, tool-call accumulation, and generator patterns all tangled together. For teaching and reuse, we want each concern separate and named explicitly.

---

## Prerequisites

- Completed the Accenture Engagement Agent notebook — you understand what an agent loop does
- `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in `.env`

---

## Setup

```bash
pixi run notebook
# open 05_Agent_Harness/Agent_Harness.ipynb
```

---

## The key output: `harness.py`

Modules 06, 07, and 08 all import from this file:

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path("../05_Agent_Harness")))
from harness import Agent, Tool
```

`harness.py` provides:

```python
@dataclass
class Tool:
    name: str
    description: str
    parameters: dict
    handler: Callable
    schema: property  # auto-built JSON schema

class Agent:
    def __init__(self, system, tools, model)
    def chat(self, message) -> str          # non-streaming
    def stream(self, message) -> Generator  # streaming
    def reset(self)                         # clear history
```

---

## What changes from agent.py to harness.py

| | `agent.py` (Engagement Agent) | `harness.py` (this notebook) |
|-|----------------------|------------------------|
| Run method | Only streaming generator | Both `chat()` and `stream()` |
| Safety | No turn limit | `MAX_TURNS = 10` |
| Tool errors | Not caught | Caught, returned as error string |
| Import style | Same-file demo tools | Designed to be imported |

---

