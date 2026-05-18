import marimo

__generated_with = "0.6.0"
app = marimo.App(width="medium", app_title="Demo Day Build: Minimal Agent Harness")


@app.cell
def __():
    import marimo as mo
    return mo,


@app.cell
def __(mo):
    mo.md(r"""
    # Demo Day Build: Minimal Agent Harness

    You just watched the demo. Now let's build it from scratch — one piece at a time.

    By the end of this notebook you'll have:
    - Made a raw LLM call
    - Added tool definitions
    - Built the agent loop
    - Added streaming
    - Understood how the Streamlit app wraps it all

    **Estimated time:** 30–40 minutes
    """)
    return


@app.cell
def __():
    import os
    from pathlib import Path
    from dotenv import load_dotenv

    load_dotenv(Path("..") / ".env")
    key = os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")
    assert key, "Set OPENAI_API_KEY or ANTHROPIC_API_KEY in ../.env"
    print("✅ API key found")
    return Path, load_dotenv, os


@app.cell
def __(mo):
    mo.md(r"""
    ---
    ## Section 1 — The LLM Call

    Before we build an agent, let's just call an LLM and read the response.
    Everything else builds on this.
    """)
    return


@app.cell
def __():
    import litellm

    MODEL = "gpt-4o-mini"

    response = litellm.completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user",   "content": "What is 2 + 2?"},
        ],
    )
    print(response.choices[0].message.content)
    return MODEL, litellm, response


@app.cell
def __(mo):
    mo.md(r"""
    ---
    ## Section 2 — Adding Tools

    Tools let the LLM ask *us* to run code on its behalf.
    We describe what each tool does, the LLM decides whether to use it,
    and we execute the call and give the result back.
    """)
    return


@app.cell
def __(Path):
    import ast

    FACTSHEET = (Path(".") / "data" / "accenture_factsheet.md").read_text()

    def search_factsheet(query: str) -> str:
        lines = FACTSHEET.splitlines()
        query_terms = query.lower().split()
        results = []
        for i, line in enumerate(lines):
            if any(term in line.lower() for term in query_terms):
                start = max(0, i - 1)
                end = min(len(lines), i + 3)
                results.append("\n".join(lines[start:end]))
        return "\n---\n".join(results[:5]) if results else "No matching content found."

    def calculate(expression: str) -> str:
        try:
            tree = ast.parse(expression, mode="eval")
            for node in ast.walk(tree):
                if not isinstance(node, (ast.Expression, ast.BinOp, ast.UnaryOp,
                                         ast.Constant, ast.Add, ast.Sub, ast.Mult,
                                         ast.Div, ast.Pow, ast.Mod, ast.USub, ast.UAdd)):
                    return f"Unsafe expression: {expression}"
            return str(eval(compile(tree, "<string>", "eval")))
        except Exception as e:
            return f"Error: {e}"

    print(calculate("4.2 * 0.127"))
    return FACTSHEET, ast, calculate, search_factsheet


@app.cell
def __(mo):
    mo.md(r"""
    ---
    ## Section 3 — The Agent Loop

    The loop:
    ```
    while True:
        response = llm(history)
        if no tool calls: break
        execute tool calls
        append results to history
    ```
    """)
    return


@app.cell
def __(MODEL, calculate, litellm, search_factsheet):
    import json

    TOOLS_SCHEMA = [
        {"type": "function", "function": {
            "name": "search_factsheet",
            "description": "Search the MWFG engagement factsheet.",
            "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]},
        }},
        {"type": "function", "function": {
            "name": "calculate",
            "description": "Evaluate a numeric math expression.",
            "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]},
        }},
    ]

    def run_agent(user_message: str) -> str:
        history = [
            {"role": "system", "content": "You help with MWFG engagement questions. Always search the factsheet first."},
            {"role": "user",   "content": user_message},
        ]
        handlers = {"search_factsheet": search_factsheet, "calculate": calculate}
        while True:
            response = litellm.completion(model=MODEL, messages=history, tools=TOOLS_SCHEMA)
            msg = response.choices[0].message
            history.append({"role": "assistant", "content": msg.content,
                            "tool_calls": [tc.model_dump() for tc in (msg.tool_calls or [])]})
            if not msg.tool_calls:
                return msg.content
            for tc in msg.tool_calls:
                name = tc.function.name
                args = json.loads(tc.function.arguments)
                result = handlers[name](**args)
                print(f"  [tool] {name}({args}) → {result[:100]}")
                history.append({"role": "tool", "tool_call_id": tc.id, "content": result})

    answer = run_agent("What are our highest-severity risks and who owns them?")
    print("\nFINAL ANSWER:")
    print(answer)
    return TOOLS_SCHEMA, json, run_agent


@app.cell
def __(mo):
    mo.md(r"""
    ---
    ## Section 4 — The Full Agent Class

    Open `agent.py` to see the production version — same logic, wrapped in a reusable class.
    """)
    return


@app.cell
def __(calculate, search_factsheet):
    from agent import Agent, Tool

    agent = Agent(
        system_prompt="You help with MWFG engagement questions. Always search the factsheet first.",
        tools=[
            Tool(name="search_factsheet", description="Search the factsheet.",
                 parameters={"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]},
                 handler=search_factsheet),
            Tool(name="calculate", description="Evaluate a math expression.",
                 parameters={"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]},
                 handler=calculate),
        ],
    )

    for token in agent.run("Who is the engagement lead and what is the total contract value?"):
        print(token, end="", flush=True)
    return Agent, Tool, agent


@app.cell
def __(mo):
    mo.md(r"""
    ---
    ## Activity: Add a Third Tool

    Add a `list_risks(severity)` tool that formats all risks at a given severity level as a table.
    Then ask: *"What are all our High-severity risks and are any blocking a milestone?"*
    """)
    return


@app.cell
def __():
    # Your code here
    pass
    return


if __name__ == "__main__":
    app.run()
