<p align="center" draggable="false"><img src="https://github.com/AI-Maker-Space/LLM-Dev-101/assets/37101144/d1343317-fa2f-41e1-8af1-1dbb18399719"
     width="200px"
     height="auto"/>
</p>

## <h1 align="center" id="heading">Pre-Session: Intro to Evals</h1>

<p align="center"><strong>Accenture Titanium Engineer Program</strong> — <em>4 flavors of LLM-as-judge on a toy ACME analyst assistant.</em></p>

### [Quicklinks](../../00_Quicklinks/README.md)
| Session Sheet | Recording     | Slides        | Repo         | Homework      | Feedback       |
|:-----------------|:-----------------|:-----------------|:-----------------|:-----------------|:-----------------|
| [Intro to Evals](../00_Docs/Modules/00_Intro_To_Evals) |[Recording!](https://us02web.zoom.us/rec/share/S5qYCkFD9nJFqw45t0jlHXhNM2dyyX_TwAnyi7v-kzuR0kZGn1pvumnRauAzgqpH.on3IkyjL75OImNRz) <br> passcode: `0b^7G.1w`| [Session 2 Slides](https://canva.link/x3wlaske1keiso7) | You are here! | [Complete Self-Assessment](https://forms.gle/A2ehJbs5E6aKGV6Y6) <br><br> [Intro to Evals](https://forms.gle/tzqLUNVkejSoTueV7) | [Feedback 4/30](https://forms.gle/sQASt9rZfqxo5ESXA) |

---

In *The AI Engineer Challenge* you ran a **vibe check** on an LLM app — you pasted in a few prompts, you read the output, you nodded or grimaced. That instinct is correct. It's also where most teams stop, and that's where things break: the next time you change a prompt, swap a model, or tighten a system message, you have no idea whether things got better or worse.

This pre-session is the smallest possible "next step." We take one toy task — a tiny **ACME analyst assistant** that answers questions about a fictional consultancy — and we score its outputs **four different ways**. There is no magic here. You still have to be thoughtful about which scoring flavor fits which question.

# Build 🏗️

Run [`Intro_to_Evals.ipynb`](Intro_to_Evals.ipynb) top-to-bottom (~15 minutes). It walks through:

1. **Setup** — load the ACME fact sheet and 6 hand-authored questions (2 factual, 2 explanatory, 2 advisory).
2. **The system under test** — a single LLM call that answers ACME questions using only the fact sheet.
3. **Demonstration of Accuracy** — same outputs scored *with* and *without* a reference. See what the no-reference judge confidently invents.
4. **Demonstration of Correctness** — exact match vs. semantic similarity (with and without reference). Watch exact match collapse on paraphrase.
5. **Demonstration of Quality** — score-only vs. score+rationale. See why the rationale is what makes a judge debuggable.
6. **Demonstration of Quantitative Vibes** — four narrow judges (clarity, coherence, helpfulness, tone) that produce a *vector* per response.
7. **Closing lessons** — seven takeaways to carry into the rest of the program.

## Setup

```bash
# 1. Sync dependencies
uv sync

# 2. Configure your provider key
cp .env.sample .env
# edit .env to fill in OPENAI_API_KEY or ANTHROPIC_API_KEY

# 3. Launch Jupyter
uv run jupyter lab
```

Then open `Intro_to_Evals.ipynb`.

**Defaults.** The notebook uses `gpt-4o-mini` as both system-under-test and judge. Override either with `DEMO_MODEL` / `DEMO_JUDGE` in `.env` if you want to try a different model (e.g. `claude-haiku-4-5-20251001`).

## A note on safety

This notebook pins `litellm==1.83.5` and uses the **SDK only** (`from litellm import completion`). All publicly disclosed LiteLLM CVEs to date are in the **proxy server** component — none affect the SDK call paths we use. Do not install the `[proxy]` extra.

# Ship 🚢

- Completed `Intro_to_Evals.ipynb` with all cells executed (judge tables visible).
- Optional: a 5-minute Loom walking through the four judge flavors and showing where each one shines and where each one lies on your run.

# Share 🚀

- 3 things you learned from running the four flavors back-to-back.
- 3 things still confusing.
- Tag `#accenture-titanium`.

# Submitting Your Homework

## Main Assignment

Follow these steps to prepare and submit your homework:

1. Pull the latest updates from upstream into the main branch of your `STAGING_Titanium` repo:
   - _(You should have completed this process already):_ For your initial repo setup see [Initial Setup](../../00_Docs/Modules/00_Dev_Setup).
   - To get the latest updates from AI Makerspace into your own fork, run:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```
2. **IMPORTANT:** Start Cursor (or your IDE) from the `00_Onramp/02_Intro_To_Evals` folder.
3. Answer **Question 1** and **Question 2** in the notebook using a `✅ Answer:` markdown cell directly beneath each question.
4. Complete the **Activity** at the end of the notebook:
   + Pick one new dimension you think the four built-in vibes miss (e.g. groundedness, hedging, jargon density, refusal appropriateness).
   + Use the `make_vibe(...)` helper to define and run your judge across all 6 rows.
   + Fill in the write-up cell with which row scored highest, which scored lowest, and whether you agree with the judge.
5. Add, commit, and push your modified `Intro_to_Evals.ipynb` to your GitHub repository.

When submitting your homework, provide:
- Your Loom video link
- The GitHub URL to your completed notebook

📝 **Submit here:** [Homework Submission Form](https://forms.gle/5CdwHGoxcTMu3hV59)
