# Spec-Driven Development & Ralph Loops

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — write a spec for a new MWFG agent feature, implement the Ralph Loop that reads the spec, writes code, runs tests, and iterates until all acceptance criteria pass.

### 🚢 Ship
Write a spec for a `weekly_digest()` tool that summarizes the week's key engagement updates. Run it through the loop until the tests pass.

### 📤 Share
Where in your group project could SDD save time vs. manual coding? What kinds of specs work well, and what breaks the loop?

---

## What this is

Spec-Driven Development is a prompting pattern where you write a precise specification — user story, acceptance criteria, implementation notes — and then use an LLM agent to implement it, with the agent looping on failing tests until the spec is satisfied.

The **Ralph Loop** (named after Ralph Wiggum's "I'm helping!" energy) is the agentic implementation cycle: write → test → reflect → rewrite → repeat.

> **Why this matters at Accenture:** SDD works today for well-scoped, testable functions. It's not magic — it requires you to write good specs. But a good spec + Ralph Loop can turn a 2-hour coding task into a 10-minute iteration cycle.

---

## Prerequisites

- Completed the Agent Harness notebook — you understand the agent loop
- Basic Python testing familiarity (pytest or doctest)

---

## Setup

```bash
pixi run notebook
# open 17_Spec_Driven_Development/Spec_Driven_Development.ipynb
```

---

## The Ralph Loop

```
Spec (user story + acceptance criteria)
    │
    ▼
[Agent] reads spec → writes implementation
    │
    ▼
[Test runner] executes acceptance criteria tests
    │
    ├── All pass → DONE ✅
    └── Some fail → [Agent] reads failures → rewrites → loop
```

---

## Data files

- `data/specs/` — spec files in markdown
- `data/implementations/` — agent-generated implementations
