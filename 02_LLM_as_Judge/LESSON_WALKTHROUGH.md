# Lesson Walkthrough — what you'll actually see

A narrative tl;dr of the four notebooks, run top-to-bottom. Assumes all cells work and at least one provider key (or local endpoint) is configured.

**Total time on a fast provider:** ~30 minutes. **On the local Nemotron+Qwen reasoning models:** ~2 hours, mostly Qwen.

---

## Notebook 00 — Vibe Check and Baseline (~10 min)

**Opening hook:** *"In The AI Engineer Challenge, you ran a vibe check on your LLM app. That instinct is correct. Today we're going to formalize it."*

Run cells in order:

1. **Setup.** A `MODEL_REGISTRY` dict gets populated from whatever's in `.env`. Print confirms which providers are live.
2. **Sanity check.** One streaming call per model — you see "ready" stream back from each, with reasoning visible in a `> 💭 thinking` block above the answer.
3. **Load the world.** The ACME fact sheet (1 pg of fictional consultancy) and the 20-question seed dataset. A pandas describe shows the type breakdown: 8 factual / 7 explanatory / 5 advisory.
4. **Streaming demo cell.** This is the wow moment. Run *one* advisory question (`"Should ACME pursue government contracts? Argue both sides."`) against one model. The cell renders live: a long quoted thinking block fills in token by token, then an "Answer" header appears, then the actual response streams in below it. You watch the model literally reason about ACME tradeoffs in real time.
5. **Batch run.** All 20 questions × N models, parallelized. Saves to `data/nb00_runs.jsonl`. Progress bar.
6. **Side-by-side viewer.** Three calls to `show(qid)` — one factual, one explanatory, one advisory. Each renders as Markdown with collapsible thinking blocks per model. You can compare two models on the same question and click open the thinking to see *why* each said what it said.
7. **The vibe check, formalized.** Three cells:
   - **Pick:** prints 10 rows numbered 0–9 with full Q/A/reference content.
   - **Score:** an editable dict cell `MY_SCORES = {0: None, 1: None, ...}`. Replace None with 1–5.
   - **Commit:** validates and merges into a dataframe, saved to `data/nb00_human_scores.jsonl`.
8. **Reflection text.** Three numbered observations: *you got tired around row 6*, *you scored two near-identical responses differently*, *you used different mental rubrics for different question types without writing them down*. The third point is the wedge for NB01.
9. **Boxplot** of your scores by model × type — even with only 10 datapoints, often shows model A beats model B on factual but ties on advisory.

**What you'll walk away believing:** vibe checks are real signal but they don't scale, aren't reproducible, and can't be diff'd across model versions.

---

## Notebook 01 — LLM-as-Judge From Scratch: The Four Flavors (~15 min compute, lots of explanation)

**Opening:** *"You scored ten rows by hand and discovered it's slow, noisy, and you used a different rubric for each question type. We're going to fix all three at once — by teaching a model to do what you just did, and writing the rubrics down explicitly."*

1. **Setup + load NB00 runs.** The dataframe from yesterday is right there.
2. **`make_judge(...)` primitive.** A small function that takes a prompt template and returns a callable. Robust JSON parsing handles reasoning-model output where the score is buried in `content` after some chatter.
3. **Smoke test.** One judge call on row 0. You see `{'judge': 'smoke', 'score': 8, 'rationale': '...'}` print. The primitive works.
4. **§2 Accuracy.** Two judges defined: `accuracy_no_ref` and `accuracy_with_ref`. Demo cell runs both on a factual row (where reference exists) and an advisory row (where it doesn't). You see the no-reference judge confidently scoring fluent-but-wrong answers high — *the judge is pattern-matching against its own training, not against truth.*
5. **§3 Correctness.** Three judges: `exact_match` (a 5-line non-LLM regex baseline), `semantic_no_ref`, `semantic_with_ref`. The takeaway lands when you see exact-match score 0 on perfectly correct paraphrases of the reference.
6. **§4 Quality.** Two versions of "rate quality 0–10" — one with empty rationale, one with forced CoT. Even on reasoning models the *visible* rationale matters: it's what lets you debug a judge later.
7. **§5 Quantitative Vibes.** Four narrow judges (clarity, coherence, helpfulness, tone) built from a `make_vibe(...)` factory. Each one rates a single dimension.
8. **§6 The big batch run.** 11 judges × ~40 rows = ~440 judge calls, parallelized with `ThreadPoolExecutor`. Slowest cell in the curriculum. Output: `data/nb01_judge_scores.jsonl` with one row per (question, model) and one column per judge.
9. **§7 The payoff plots.**
   - A **correlation heatmap** of all 11 judges. You see `accuracy_with_ref` and `semantic_with_ref` correlate ~0.8 on factual rows; `vibe_tone` barely correlates with anything; `exact_match` correlates with `accuracy_with_ref` only on factual rows.
   - A **bar plot of mean score by judge × question type**. Each judge has a regime where it shines and one where it falls apart. Visual proof that "different flavors measure different things."
   - A **human-vs-judge correlation table** if you scored enough rows in NB00. Reveals which judge most matches your gut.
10. **Closing lessons.** Five numbered beliefs, including: *vibes are a vector, not a number — aggregating to a mean throws away the signal that makes vibes useful.*

**What you'll walk away believing:** LLM judges are real, the disagreements between flavors are themselves informative, and the right metric depends on the question type.

---

## Notebook 02 — Beyond Vibes (~15 min)

**Opening:** *"NB01 was a love letter to LLM-as-judge. This notebook is the counter-weight."*

1. **§1 Classical metrics.** `token_f1`, `rouge_l_f1`, regex contains-check, JSON-schema validity. Pure functions, instant. Plotted as boxplots by question type — explanatory questions score highest on both because the reference and response overlap in vocabulary; factual short-references score lower because the model elaborates. You internalize: classical metrics are free, fast, and reproducible — *pair them with LLM judges, don't replace them*.
2. **§2 Cost & latency.** A small re-run (5 questions × all models) using `litellm.completion_cost`. Two scatter plots: quality vs latency, quality vs $. Local models cluster at $0 with high latency; hosted models the opposite. You see the frontier — *a 9.5 from a model that takes 30s and costs $0.20/call may not beat a 9.0 that takes 1s and costs $0.001*.
3. **§3 Judge bias (same-family).** Two judges grade the same SUT outputs. A 2×2 pivot shows mean scores per (SUT family × judge family). Diagonal vs off-diagonal: *did each judge score its own family higher?* You see the gap quantified.
4. **§4 Same-size judges.** A small judge and a big judge each rate the same outputs on **clarity** (narrow rubric) and **quality** (open-ended). The clarity correlation between judge sizes will be high; the quality correlation will be lower. Lesson: *narrow rubrics survive judge-size reduction; open-ended rubrics don't.*
5. **§5 Meta-prompting (the payoff).**
   - Find the 5 worst-rated rows by `quality_with_cot`.
   - Hand them + the current SUT system prompt to a *reflector* LLM and ask it to rewrite the prompt to fix the failure mode.
   - Re-run the SUT on those 5 questions with the new prompt.
   - Re-judge. Print the delta.
   - The cell either prints a positive mean delta (eval loop worked!) or doesn't (now you know *why eval has to sit in the middle of the loop* — without it, you'd have shipped the change blindly).

   Explicit AIE Challenge callback in the markdown: *"This is the automated version of the loop you ran by hand — and now you can tell which prompt is actually better."*
6. **§6 The lessons restated.** Six numbered beliefs.

**What you'll walk away believing:** LLM-as-judge is one tool in a kit. Latency, cost, classical metrics, and judge-family awareness all matter — and the whole point of having scores is so you can close the improvement loop.

---

## Notebook 03 — Productionizing with Inspect AI (~10 min)

**Opening:** *"You've built everything in plain Python. That was the point: understand evals from first principles before you adopt a framework. Now we port it."*

1. **§1 Dataset expansion.** The 20 hand-authored seeds become ~80 via an LLM that's prompted with the fact sheet + examples. **Manual review pass:** the cell after dedupes near-identical questions and drops empties. Saved to `data/expanded_questions.jsonl`. Important — text explicitly says *this is not a magic step; you must review what comes out*.
2. **§2 Inspect AI primer.** A 5-row table mapping the framework's vocabulary: `Sample`, `Dataset`, `Solver`, `Scorer`, `Task`.
3. **Model config cell.** Re-exports the local API base under `OPENAI_BASE_URL` so Inspect's OpenAI-compatible client points at the same servers we used in NB00–02.
4. **First Task.** `acme_factual_qa()` — `Task(dataset=…, solver=[system_message(SYSTEM), generate()], scorer=model_graded_qa(...))`. Runs with `inspect_eval(..., limit=10)`. You see Inspect's results object with `accuracy`, `stderr`, etc.
5. **Custom scorer.** `vibes_scorer()` — a `@scorer` that calls `get_model()` to get a judge, asks for the four-vibe vector as JSON, parses it, returns the mean. This is the canonical pattern for any non-standard rubric.
6. **Run the advisory task.** Same pattern, `limit=5`.
7. **Inspect view.** Markdown tells you to open a terminal and run `uv run inspect view --log-dir logs` for the browser UI showing every sample, scorer call, and model exchange.
8. **§3 The honest tradeoff table.** A 5-row "Gained / Lost" comparison.
9. **§4 Capstone Challenge.**
   - Design and implement a **fifth judge flavor** not covered in NB01–02.
   - Implement it twice: from scratch (NB01 style) and as an Inspect `@scorer` (NB03 style).
   - Run on the full ~80-row expanded dataset across at least 2 models.
   - Pass an adversarial sanity check (one example expected high, one expected low).
   - Suggested directions: groundedness, refusal appropriateness, jargon density, citation precision, hedging.
   - **Deliverable:** 3-bullet writeup + 5-min Loom.
   - **Bonus:** combine your judge with NB02's meta-prompting loop.

**What you'll walk away with:** a working Inspect AI eval your teammates can re-run, an opinion on when to adopt a framework, and a capstone exercise that forces you to design your own metric.

---

## The arc, end to end

| Stage | What happened | The single sentence |
|---|---|---|
| Before NB00 | You think vibe-checking = subjective and unscalable | *"My instinct is right but it doesn't scale."* |
| End of NB00 | You've manually scored 10 rows into a dataframe | *"Even my own scoring isn't reproducible."* |
| End of NB01 | You've run 11 LLM judges and seen them disagree | *"Different judges measure different things — and that's the point."* |
| End of NB02 | You've added classical metrics, cost/latency, bias detection, meta-prompting | *"Eval is a substrate. Improvement is the gradient."* |
| End of NB03 | You've shipped a real Inspect eval and tackled the capstone | *"I can hand this to my team and they can run it without me."* |

The throughline is the **ACME assistant** — the same toy SUT, scored 11 ways in NB01, instrumented for cost in NB02, productionized in NB03. The same fact sheet, the same 20+80 questions, the same model registry. By the end, you've built **one eval pipeline you understand from the metal up**, and you've felt — not just been told — why each layer exists.
