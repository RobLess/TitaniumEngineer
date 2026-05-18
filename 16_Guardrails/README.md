# Guardrails for Agent Safety

## 🏗️ Build | 🚢 Ship | 📤 Share

### 🏗️ Build
Complete all tasks — implement input guardrails (topic relevance, PII detection) and output guardrails (hallucination check, length limits) from scratch, then test them with adversarial prompts against the MWFG agent.

### 🚢 Ship
Design and implement a "client-appropriate tone" output guardrail that flags casual or unprofessional language in agent responses before they're shown to the user.

### 📤 Share
For the MWFG deployment: which guardrails would you recommend as mandatory, which as optional, and which as too expensive for the use case?

---

## What this is

Guardrails are validation layers around an agent's inputs and outputs. They don't fix bad prompts — they catch problems before they reach the user or the LLM. Built from scratch: no guardrails-ai dependency, just Python and LLM-as-judge.

> **Why this matters at Accenture:** An engagement assistant that happily answers questions about competitors, exposes PII, or gives ungrounded financial advice is a liability. Guardrails are non-negotiable for client-facing AI.

---

## Prerequisites

- Completed the Vibe Check to LLM-as-Judge notebooks — you understand LLM-as-judge patterns
- Completed the Capstone notebook — you have a full agent to protect

---

## Setup

```bash
pixi run notebook
# open 16_Guardrails/Guardrails.ipynb
```

---

## The guardrail stack

```
User input → [Input Guardrails] → Agent → [Output Guardrails] → Response
```

| Layer | Check | Action on fail |
|-------|-------|---------------|
| Input | Topic relevance (is this MWFG-related?) | Reject with explanation |
| Input | PII detection (names, account numbers) | Redact or reject |
| Output | Hallucination check (grounded in context?) | Flag or re-generate |
| Output | Length limit | Truncate with summary |
| Output | Tone check | Flag for review |
