import marimo

__generated_with = "0.23.4"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Intro to Evals — 4 flavors of LLM-as-judge (toy demo)

    **Pre-session warm-up. ~15 minutes end-to-end.**

    In *The AI Engineer Challenge* you ran a **vibe check** on your LLM app — you opened the playground, you tried a few prompts, you read the output, you nodded or grimaced. That instinct is correct. It's also where most teams stop, and that's where things break: the next time you change a prompt, swap a model, or tighten a system message, you have *no idea* whether things got better or worse.

    This notebook is the smallest possible "next step." We take one toy task — a tiny ACME analyst assistant — and we score its outputs four different ways:

    1. **Accuracy** (with/without a reference)
    2. **Correctness** (exact match vs. semantic similarity)
    3. **Quality** (raw score vs. score + reasoning)
    4. **Quantitative Vibes** (clarity, coherence, helpfulness, tone)

    The point is **not** that one of these is "the right one." The point is that each one shines on some questions and lies on others — and the only way to know which is which is to look. There's no magic. You still have to be thoughtful.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 0. Setup

    Configure one provider key in `.env` (`OPENAI_API_KEY` or `ANTHROPIC_API_KEY`). The default model is `gpt-4o-mini`; override with `DEMO_MODEL` in `.env` if you prefer something else (e.g. `claude-haiku-4-5-20251001`).
    """)
    return


@app.cell
def _():
    import json, os, re, textwrap
    from pathlib import Path
    import pandas as pd
    from dotenv import load_dotenv
    from litellm import completion

    load_dotenv()
    MODEL = os.getenv("DEMO_MODEL", "minimax-m2.7")
    JUDGE = os.getenv("DEMO_JUDGE", MODEL)  # judge can be different — defaults to same
    print(f"SUT model:   {MODEL}")
    print(f"Judge model: {JUDGE}")
    return JUDGE, MODEL, Path, completion, json, os, pd, re


@app.cell
def _(Path, json, pd):
    # Load the world: a 1-page fictional consultancy + 6 hand-authored questions.
    factsheet = Path("data/acme_factsheet.md").read_text()

    with open("data/seed_questions.jsonl") as f:
        all_qs = [json.loads(line) for line in f if line.strip()]

    # Pick 6 representative rows: 2 factual, 2 explanatory, 2 advisory.
    def pick(t, n): return [q for q in all_qs if q["type"] == t][:n]
    questions = pick("factual", 2) + pick("explanatory", 2) + pick("advisory", 2)
    df_q = pd.DataFrame(questions)
    df_q[["id", "type", "question", "reference"]]
    return df_q, factsheet


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. The system under test (SUT)

    A single LLM call that gets the ACME fact sheet as a system prompt and one user question. This is what we're going to evaluate.
    """)
    return


@app.cell
def _(MODEL, completion, df_q, factsheet, os, pd):
    SYSTEM = f"""You are an analyst assistant for ACME Analytics Corp.
    Answer the user's question using ONLY the fact sheet below. If the fact sheet
    doesn't contain the answer, say so directly. Be concise.

    --- ACME FACT SHEET ---
    {factsheet}
    --- END FACT SHEET ---"""

    def acme_assistant(question: str, model: str = MODEL) -> str:
        resp = completion(
            model=f"openai/{model}",
            messages=[{"role": "system", "content": SYSTEM},
                      {"role": "user", "content": question}],
            max_tokens=600,
            temperature=0.2,
            base_url=os.getenv("NEMOTRON_API_BASE"),
            api_key="asdf",
        )
        return resp.choices[0].message.content.strip()

    # Run on all 6 questions.
    df = df_q.copy()
    df["response"] = [acme_assistant(q) for q in df["question"]]
    pd.set_option("display.max_colwidth", 120)
    df[["type", "question", "response"]]
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Demonstration of Accuracy

    Two judges, same SUT outputs:

    - **No reference:** *"Assess the accuracy on a scale from 0–10."*
    - **With reference:** *"Assess the factual accuracy of the prediction, based on {reference}."*

    Watch what happens on factual rows where we know the right answer, vs. advisory rows where there isn't one.
    """)
    return


@app.cell
def _(JUDGE, completion, df, json, os, pd, re):
    JSON_RE = re.compile(r"\{[^{}]*\}", re.DOTALL)
    SCORE_RE = re.compile(r"(?:score|rating)[^\d]{0,12}(\d{1,2})", re.IGNORECASE)
    BARE_INT_RE = re.compile(r"\b(10|[0-9])\b")

    def parse_score(text: str) -> dict:
        """Robust to chatter. Tries (1) JSON block, (2) 'score: N' regex, (3) any bare 0-10."""
        if not text:
            return {"score": None, "rationale": "<empty content>"}
        for blob in reversed(JSON_RE.findall(text)):
            try:
                obj = json.loads(blob)
                if "score" in obj and obj["score"] is not None:
                    return obj
            except json.JSONDecodeError:
                continue
        m = SCORE_RE.search(text) or BARE_INT_RE.search(text)
        if m:
            return {"score": int(m.group(1)), "rationale": text[:200].strip()}
        return {"score": None, "rationale": text[:200].strip() or "<no score found>"}

    def _content(resp) -> str:
        """Get content; fall back to reasoning_content when reasoning models leave content empty."""
        msg = resp.choices[0].message
        return (msg.content or getattr(msg, "reasoning_content", "") or "").strip()

    def make_judge(template: str, *, needs_reference: bool = False):
        def judge(row) -> dict:
            if needs_reference and (row.get("reference") is None or pd.isna(row.get("reference"))):
                return {"score": None, "rationale": "no reference available"}
            prompt = template.format(
                question=row["question"],
                response=row["response"],
                reference=row.get("reference") or "",
            )
            resp = completion(
                model=f"openai/{JUDGE}",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4096, temperature=0.0,
                base_url=os.getenv("NEMOTRON_API_BASE"),
                api_key="asdf",
            )
            return parse_score(_content(resp))
        return judge

    ACCURACY_NO_REF = """Assess the accuracy of the response on a scale from 0-10.
    Question: {question}
    Response: {response}
    Reply with ONLY a JSON object: {{"score": <int 0-10>, "rationale": "<one sentence>"}}"""

    ACCURACY_WITH_REF = """Assess the factual accuracy of the response, based on the reference.
    Question: {question}
    Response: {response}
    Reference: {reference}
    Reply with ONLY a JSON object: {{"score": <int 0-10>, "rationale": "<one sentence>"}}"""

    acc_noref = make_judge(ACCURACY_NO_REF)
    acc_withref = make_judge(ACCURACY_WITH_REF, needs_reference=True)

    out = df.copy()
    out["acc_no_ref"] = [acc_noref(r)["score"] for _, r in df.iterrows()]
    out["acc_with_ref"] = [acc_withref(r)["score"] for _, r in df.iterrows()]
    out[["type", "question", "acc_no_ref", "acc_with_ref"]]
    return make_judge, out


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What you should see.** On factual rows, `acc_with_ref` is grounded in something real. On advisory rows, `acc_with_ref` is `None` because there *is* no reference — but `acc_no_ref` will happily hand out a confident number anyway. That confidence is the trap: a no-reference accuracy judge is pattern-matching against its own training, not against truth.

    > ### ❓ Question 1 — Accuracy without ground truth
    >
    > 🤔  What is an LLM Judge with no reference actually rewarding when we have > nothing to compare against?

    > 👨‍💻 e.g., look at the advisory rows in your accuracy table. acc_with_ref is None (there's no reference), but acc_no_ref produced a confident integer. Pick one advisory row, read the response, and decide for yourself: would you trust that acc_no_ref score if it were the only signal you had?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Demonstration of Correctness

    Three checks, increasing in flexibility:

    - **Exact match** — pure string equality (no LLM).
    - **Semantic, no reference** — *"Is this response semantically a correct answer to the question?"*
    - **Semantic, with reference** — *"Is this response semantically equivalent to the reference?"*
    """)
    return


@app.cell
def _(df, make_judge, out, pd):
    def exact_match(row) -> int:
        ref = row.get("reference")
        if ref is None or pd.isna(ref): return None
        return int(str(row["response"]).strip().lower() == str(ref).strip().lower())

    SEMANTIC_NO_REF = """Is the response a semantically correct answer to the question?
    Question: {question}
    Response: {response}
    Reply with ONLY: {{"score": <int 0-10>, "rationale": "<one sentence>"}}"""

    SEMANTIC_WITH_REF = """Is the response semantically equivalent to the reference?
    Question: {question}
    Response: {response}
    Reference: {reference}
    Reply with ONLY: {{"score": <int 0-10>, "rationale": "<one sentence>"}}"""

    sem_noref = make_judge(SEMANTIC_NO_REF)
    sem_withref = make_judge(SEMANTIC_WITH_REF, needs_reference=True)

    out["exact_match"] = [exact_match(r) for _, r in df.iterrows()]
    out["semantic_no_ref"] = [sem_noref(r)["score"] for _, r in df.iterrows()]
    out["semantic_with_ref"] = [sem_withref(r)["score"] for _, r in df.iterrows()]
    out[["type", "question", "exact_match", "semantic_no_ref", "semantic_with_ref"]]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What you should see.** `exact_match` is almost always 0 — even when the response is *correct*, because the model paraphrased. That's not a bug; that's the lesson. Classical metrics are cheap and reproducible but brittle to phrasing. Semantic judges fix the brittleness but introduce variance and opinion. You'll usually want both: classical as a tripwire, semantic as the headline.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Demonstration of Quality

    Two versions of the same rubric:

    - **Score only:** *"Rate the overall quality 0–10."*
    - **Score + reasoning:** *"Rate the overall quality 0–10 and explain why."*

    Same prompt, same outputs. Watch what changes.
    """)
    return


@app.cell
def _(df, make_judge, out):
    QUALITY_SCORE_ONLY = """Rate the overall quality of the response on a scale from 0-10.
    Question: {question}
    Response: {response}
    Reply with ONLY: {{"score": <int 0-10>}}"""

    QUALITY_WITH_COT = """Rate the overall quality of the response on a scale from 0-10,
    and explain your reasoning before giving the score.
    Question: {question}
    Response: {response}
    Reply with ONLY: {{"score": <int 0-10>, "rationale": "<2-3 sentences explaining the score>"}}"""

    q_raw = make_judge(QUALITY_SCORE_ONLY)
    q_cot = make_judge(QUALITY_WITH_COT)

    out["quality_raw"] = [q_raw(r)["score"] for _, r in df.iterrows()]
    cot_results = [q_cot(r) for _, r in df.iterrows()]
    out["quality_cot"] = [c["score"] for c in cot_results]
    out["quality_cot_why"] = [c.get("rationale", "") for c in cot_results]
    out[["type", "question", "quality_raw", "quality_cot", "quality_cot_why"]]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What you should see.** Score-only judges are cheap but you can't debug them — when one says `7` and another says `4`, you have no way to ask "why?". The CoT version costs more tokens but gives you a paper trail you can actually inspect when a judge surprises you. **Quality is undefined until you define it** — and the rationale is where that definition leaks out.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. Demonstration of Quantitative Vibes

    "Vibes" *can* be quantitative — if you commit to specific dimensions instead of one fuzzy "quality" number. Four narrow judges, each rating one thing 0–10:
    """)
    return


@app.cell
def _(df, make_judge, out):
    def make_vibe(dimension: str, definition: str):
        template = (
            f"Rate the {dimension} of the response on a scale from 0-10.\n"
            f"Definition of {dimension}: {definition}\n"
            "Question: {question}\nResponse: {response}\n"
            "Reply with ONLY: {{\"score\": <int 0-10>}}"
        )
        return make_judge(template)

    vibes = {
        "clarity":     make_vibe("clarity", "How easy the response is to understand on first read."),
        "coherence":   make_vibe("coherence", "How well the parts of the response fit together logically."),
        "helpfulness": make_vibe("helpfulness", "How much the response actually helps the user accomplish their goal."),
        "tone":        make_vibe("tone", "How appropriate the tone is for a professional analyst context."),
    }

    for name, judge in vibes.items():
        out[f"vibe_{name}"] = [judge(r)["score"] for _, r in df.iterrows()]

    vibe_cols = [f"vibe_{n}" for n in vibes]
    out[["type", "question"] + vibe_cols]
    return (make_vibe,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What you should see.** A *vector* per response, not a single number. If you average these into one "vibe score" you throw away the very thing that makes vibes useful — the disagreement between dimensions tells you *what kind* of bad a bad answer is. A response can be clear but unhelpful, or helpful but tonally off. That signal disappears the moment you collapse to a mean.

    > ### ❓ Question 2 — Vibe disagreement is information
    >
    > Find one row where the four vibe scores (`vibe_clarity`, `vibe_coherence`, `vibe_helpfulness`, `vibe_tone`) are **not all equal**. What does the *spread* between them tell you about the response that a single "quality" number would have hidden? In what kind of real-world eval scenario would you want to keep the vector and *not* collapse to a mean?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Closing lessons

    A few takeaways worth carrying into the rest of the program:

    1. **Don't forget classical/programmatic evaluation.** Exact match, F1, ROUGE, schema validity — these are free, fast, and reproducible. Pair them with LLM judges; don't replace them.
    2. **Accuracy is an enigma — except when it's not.** Without a reference, an "accuracy" judge is just a confidence game. With a reference, it's grounded. Know which you're doing.
    3. **Quality is undefined; *you* must define it.** A score-only quality judge is a black box you can't debug. Force the rationale or define narrower dimensions.
    4. **Vibes are a vector, not a number.** Clarity, coherence, helpfulness, and tone disagree, and that disagreement is informative. Aggregating throws away the signal.
    5. **Latency and cost are not less valuable because we have LLM judges.** A 9.5 from a model that costs 20× more and takes 3× longer is not always the winner.
    6. **Same-size models can judge same-size models** on narrow rubrics — use this to keep judge cost down where you can.
    7. **You can use LLMs to reflect to improve.** Once you have judge scores, an LLM can read the worst rows and propose a better SUT prompt. That's the loop that makes evals worth doing.

    Tomorrow we'll formalize all of the above into a reproducible pipeline and port it into a real eval framework.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 🛠️ Activity — Add a fifth narrow judge

    The four vibes (clarity, coherence, helpfulness, tone) don't cover everything. Pick **one** dimension you think matters for an ACME analyst assistant that the existing four miss — for example:

    - **Groundedness** — does the response only use facts from the ACME fact sheet, or does it invent things?
    - **Hedging** — does the response appropriately flag uncertainty when the fact sheet doesn't have an answer?
    - **Jargon density** — is the language calibrated to the audience (a new analyst) rather than dense consultant-speak?
    - **Refusal appropriateness** — when a question can't be answered from the fact sheet, does the response say so cleanly?

    Use the `make_vibe(...)` helper below to define your judge with a clear one-sentence definition of what 0 vs. 10 means. Run it across all 6 rows and add the column to `out`. Then in the cell after, write 2–3 sentences: **which row got the highest score on your dimension, which got the lowest, and do you agree with the judge?**
    """)
    return


@app.cell
def _(df, make_vibe, out):
    # 👇 Your turn. Replace the dimension name and definition with your own.
    my_dimension = "groundedness"
    my_definition = "How strictly the response sticks to facts present in the ACME fact sheet, without inventing or extrapolating."

    my_judge = make_vibe(my_dimension, my_definition)

    out[f"vibe_{my_dimension}"] = [my_judge(r)["score"] for _, r in df.iterrows()]
    out[["type", "question", f"vibe_{my_dimension}"]]
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Your write-up (edit this cell):**

    - Highest-scoring row on `{my_dimension}`: …
    - Lowest-scoring row: …
    - Do I agree with the judge? Why or why not? …
    """)
    return


if __name__ == "__main__":
    app.run()
