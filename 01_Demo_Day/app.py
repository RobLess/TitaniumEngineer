"""
Demo Day: Accenture Consulting Assistant
Osaka Jade theme — OpenCode-inspired layout.
"""

import ast
import os
import re
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from agent import Agent, Tool

load_dotenv(Path(__file__).parent.parent / ".env")

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="MWFG · Consulting Assistant",
    page_icon="🟩",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Osaka Jade theme — OpenCode-inspired
# ---------------------------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:ital,wght@0,400;0,500;1,400&display=swap');

/* ── Design tokens ──────────────────────────────────────────────────────── */
:root {
  --bg:          #00141a;
  --bg-surface:  #001e27;
  --bg-panel:    #002a38;
  --bg-elevated: #003347;
  --jade:        #2aa298;
  --jade-bright: #2beede;
  --jade-dim:    #1d6e68;
  --blue:        #278bd3;
  --blue-bright: #47adf5;
  --green:       #859900;
  --green-b:     #b7fa00;
  --yellow:      #b38600;
  --red:         #dc312e;
  --red-b:       #f65351;
  --text:        #cdd3d5;
  --text-bright: #ede7d4;
  --text-muted:  #4a6570;
  --text-code:   #2beede;
  --border:      #0a2a35;
  --border-mid:  #0d3d4d;
  --border-jade: #1d6e68;
  --radius:      6px;
}

/* ── Global ─────────────────────────────────────────────────────────────── */
* { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"], .stApp {
  background-color: var(--bg) !important;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  color: var(--text);
}

/* Hide Streamlit chrome */
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border-mid); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--jade-dim); }

/* ── Sidebar ────────────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
  background-color: var(--bg-surface) !important;
  border-right: 1px solid var(--border-mid) !important;
}

[data-testid="stSidebar"] * { color: var(--text) !important; }

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
  color: var(--jade-bright) !important;
  font-size: 0.8rem !important;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  font-weight: 600;
}

[data-testid="stSidebar"] hr {
  border-color: var(--border-mid) !important;
  margin: 0.75rem 0 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li { font-size: 0.8rem !important; color: var(--text-muted) !important; }

[data-testid="stSidebar"] code {
  background: var(--bg-elevated) !important;
  color: var(--jade-bright) !important;
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 0.72rem !important;
  padding: 1px 5px !important;
  border-radius: 3px !important;
}

/* Sidebar selectbox */
[data-testid="stSidebar"] [data-testid="stSelectbox"] > div > div {
  background-color: var(--bg-elevated) !important;
  border: 1px solid var(--border-jade) !important;
  color: var(--jade-bright) !important;
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 0.8rem !important;
  border-radius: var(--radius) !important;
}

/* Sidebar text input */
[data-testid="stSidebar"] [data-testid="stTextInput"] input {
  background-color: var(--bg-elevated) !important;
  border: 1px solid var(--border-jade) !important;
  color: var(--text-bright) !important;
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 0.78rem !important;
  border-radius: var(--radius) !important;
}

/* Sidebar button */
[data-testid="stSidebar"] .stButton > button {
  background-color: transparent !important;
  border: 1px solid var(--border-jade) !important;
  color: var(--text-muted) !important;
  font-size: 0.75rem !important;
  font-family: 'JetBrains Mono', monospace !important;
  letter-spacing: 0.05em;
  border-radius: var(--radius) !important;
  width: 100% !important;
  padding: 0.35rem 0.75rem !important;
  transition: border-color 0.15s, color 0.15s;
}
[data-testid="stSidebar"] .stButton > button:hover {
  border-color: var(--jade) !important;
  color: var(--jade-bright) !important;
  background-color: var(--bg-panel) !important;
}

/* ── Main content area ──────────────────────────────────────────────────── */
[data-testid="stMain"] {
  background-color: var(--bg) !important;
}

/* Page header */
h1 {
  font-size: 0.85rem !important;
  font-weight: 500 !important;
  color: var(--text-muted) !important;
  letter-spacing: 0.06em;
  font-family: 'JetBrains Mono', monospace !important;
  padding-bottom: 0 !important;
  margin-bottom: 0 !important;
}

/* Caption under title */
[data-testid="stCaptionContainer"] p {
  color: var(--text-muted) !important;
  font-size: 0.72rem !important;
  font-family: 'JetBrains Mono', monospace !important;
  margin-top: 2px !important;
}

/* Divider */
hr { border-color: var(--border-mid) !important; margin: 0.5rem 0 !important; }

/* ── Chat messages ──────────────────────────────────────────────────────── */
[data-testid="stChatMessage"] {
  background-color: transparent !important;
  border: none !important;
  padding: 0.1rem 0 !important;
  gap: 0.75rem !important;
}

/* Avatar */
[data-testid="stChatMessage"] [data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessage"] [data-testid="stChatMessageAvatarAssistant"] {
  width: 24px !important;
  height: 24px !important;
  min-width: 24px !important;
  border-radius: 4px !important;
  font-size: 0.7rem !important;
  line-height: 24px !important;
}

/* User avatar */
[data-testid="stChatMessageAvatarUser"] {
  background-color: var(--blue) !important;
}

/* Assistant avatar */
[data-testid="stChatMessageAvatarAssistant"] {
  background-color: var(--jade-dim) !important;
}

/* Message content wrapper */
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li {
  font-size: 0.88rem !important;
  line-height: 1.65 !important;
  color: var(--text-bright) !important;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] code {
  background-color: var(--bg-elevated) !important;
  color: var(--text-code) !important;
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 0.78rem !important;
  padding: 1px 5px !important;
  border-radius: 3px !important;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] pre {
  background-color: var(--bg-elevated) !important;
  border: 1px solid var(--border-mid) !important;
  border-radius: var(--radius) !important;
  padding: 0.75rem 1rem !important;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] pre code {
  background: transparent !important;
  padding: 0 !important;
  font-size: 0.78rem !important;
}

/* ── Tool call blocks ───────────────────────────────────────────────────── */
.tool-call {
  background-color: var(--bg-panel);
  border: 1px solid var(--border-mid);
  border-left: 3px solid var(--jade);
  border-radius: var(--radius);
  padding: 0.5rem 0.85rem;
  margin: 0.4rem 0;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.75rem;
  line-height: 1.55;
  color: var(--text-muted);
}

.tool-call .tool-name {
  color: var(--jade-bright);
  font-weight: 500;
}

.tool-call .tool-result {
  color: var(--text);
  margin-top: 0.25rem;
  border-top: 1px solid var(--border);
  padding-top: 0.25rem;
}

/* ── Chat input ─────────────────────────────────────────────────────────── */
[data-testid="stChatInput"] {
  background-color: var(--bg-surface) !important;
  border-top: 1px solid var(--border-mid) !important;
  padding: 0.75rem 1rem !important;
}

[data-testid="stChatInputTextArea"] {
  background-color: var(--bg-elevated) !important;
  border: 1px solid var(--border-jade) !important;
  border-radius: var(--radius) !important;
  color: var(--text-bright) !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 0.875rem !important;
  caret-color: var(--jade-bright) !important;
}

[data-testid="stChatInputTextArea"]:focus {
  border-color: var(--jade) !important;
  box-shadow: 0 0 0 2px rgba(42,162,152,0.15) !important;
  outline: none !important;
}

[data-testid="stChatInputSubmitButton"] button {
  background-color: var(--jade-dim) !important;
  border: none !important;
  color: var(--bg) !important;
  border-radius: var(--radius) !important;
  transition: background-color 0.15s;
}
[data-testid="stChatInputSubmitButton"] button:hover {
  background-color: var(--jade) !important;
}

/* ── Status badge (used in header) ─────────────────────────────────────── */
.status-bar {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.35rem 0;
  margin-bottom: 0.5rem;
  border-bottom: 1px solid var(--border-mid);
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.7rem;
  color: var(--text-muted);
}
.status-bar .dot {
  width: 6px; height: 6px;
  border-radius: 50%;
  background-color: var(--jade);
  display: inline-block;
  box-shadow: 0 0 6px var(--jade);
}
.status-bar .model-tag {
  color: var(--jade-bright);
  background: var(--bg-panel);
  border: 1px solid var(--border-jade);
  padding: 1px 7px;
  border-radius: 3px;
  font-size: 0.68rem;
}
.status-bar .sep { color: var(--border-mid); }

/* ── Shortcut hints in sidebar ──────────────────────────────────────────── */
.kbd {
  display: inline-block;
  background: var(--bg-elevated);
  border: 1px solid var(--border-mid);
  border-bottom: 2px solid var(--border-mid);
  border-radius: 3px;
  padding: 0 4px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.65rem;
  color: var(--text-muted);
  line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------

with st.sidebar:
    st.markdown(
        '<div style="display:flex;align-items:center;gap:8px;padding:4px 0 8px;">'
        '<span style="width:8px;height:8px;border-radius:2px;background:#2aa298;display:inline-block;"></span>'
        '<span style="font-family:JetBrains Mono,monospace;font-size:0.78rem;'
        'color:#2beede;letter-spacing:0.1em;font-weight:600;">MWFG ASSISTANT</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown("### Model")
    model = st.selectbox(
        "model",
        ["gpt-4o-mini", "gpt-4o", "claude-haiku-4-5-20251001", "claude-sonnet-4-6"],
        index=0,
        label_visibility="collapsed",
    )

    st.markdown("### API Key")
    api_key_input = st.text_input(
        "api_key",
        type="password",
        placeholder="sk-… or leave blank to use .env",
        label_visibility="collapsed",
    )
    if api_key_input:
        if model.startswith("claude"):
            os.environ["ANTHROPIC_API_KEY"] = api_key_input
        else:
            os.environ["OPENAI_API_KEY"] = api_key_input

    st.divider()

    st.markdown("### Tools")
    st.markdown(
        '<div style="font-family:JetBrains Mono,monospace;font-size:0.72rem;'
        'line-height:1.8;color:#2aa298;">'
        '⬡ &nbsp;search_factsheet<br>'
        '⬡ &nbsp;calculate'
        '</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    st.markdown("### Shortcuts")
    st.markdown(
        '<div style="font-size:0.72rem;line-height:2;color:#4a6570;font-family:JetBrains Mono,monospace;">'
        '<span class="kbd">Enter</span> &nbsp;send &nbsp;&nbsp;'
        '<span class="kbd">Shift+Enter</span> &nbsp;newline'
        '</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    if st.button("⌫  Clear conversation"):
        st.session_state.messages = []
        st.session_state.agent = None
        st.rerun()

    st.markdown(
        '<div style="margin-top:1.5rem;font-family:JetBrains Mono,monospace;'
        'font-size:0.65rem;color:#0d3d4d;line-height:1.8;">'
        '1 loop · 2 tools · 1 LLM<br>'
        'agent.py &lt; 80 lines'
        '</div>',
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------

FACTSHEET = (Path(__file__).parent / "data" / "accenture_factsheet.md").read_text()


def search_factsheet(query: str) -> str:
    """Simple keyword search — no vector DB needed for a demo."""
    lines = FACTSHEET.splitlines()
    query_terms = query.lower().split()
    results = []
    for i, line in enumerate(lines):
        if any(term in line.lower() for term in query_terms):
            start = max(0, i - 1)
            end = min(len(lines), i + 3)
            results.append("\n".join(lines[start:end]))
    if not results:
        return "No matching content found in the factsheet for that query."
    return "\n---\n".join(results[:5])


def calculate(expression: str) -> str:
    """Safely evaluate a numeric expression."""
    try:
        tree = ast.parse(expression, mode="eval")
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Expression, ast.BinOp, ast.UnaryOp,
                                     ast.Constant, ast.Add, ast.Sub, ast.Mult,
                                     ast.Div, ast.Pow, ast.Mod, ast.USub, ast.UAdd)):
                return f"Unsafe expression: {expression}"
        result = eval(compile(tree, "<string>", "eval"))  # noqa: S307
        return str(result)
    except Exception as e:
        return f"Error: {e}"


TOOLS = [
    Tool(
        name="search_factsheet",
        description="Search the MWFG engagement factsheet for relevant information. Use this to answer questions about the client, workstreams, budget, risks, team, or milestones.",
        parameters={
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Keywords to search for"}},
            "required": ["query"],
        },
        handler=search_factsheet,
    ),
    Tool(
        name="calculate",
        description="Evaluate a numeric expression. Use for budget math, percentage calculations, or projections.",
        parameters={
            "type": "object",
            "properties": {"expression": {"type": "string", "description": "A safe numeric expression, e.g. '4.2 * 0.127'"}},
            "required": ["expression"],
        },
        handler=calculate,
    ),
]

SYSTEM_PROMPT = """You are an AI assistant for an Accenture engagement team working with MidWest Financial Group (MWFG).
You have access to the engagement factsheet and a calculator.
Always search the factsheet before answering questions about the client or engagement.
Be concise, precise, and professional — your audience is a consulting team."""

# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state or st.session_state.get("last_model") != model:
    st.session_state.agent = Agent(SYSTEM_PROMPT, TOOLS, model=model)
    st.session_state.last_model = model

# ---------------------------------------------------------------------------
# Header status bar
# ---------------------------------------------------------------------------

msg_count = len([m for m in st.session_state.messages if m["role"] == "user"])
st.markdown(
    f'<div class="status-bar">'
    f'<span class="dot"></span>'
    f'<span style="color:#cdd3d5;letter-spacing:0.08em;">MWFG · Consulting Assistant</span>'
    f'<span class="sep">│</span>'
    f'<span class="model-tag">{model}</span>'
    f'<span class="sep">│</span>'
    f'<span>{msg_count} turn{"s" if msg_count != 1 else ""}</span>'
    f'</div>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Chat history
# ---------------------------------------------------------------------------

def render_message_content(content: str) -> None:
    """Render message content, styling tool call blocks specially."""
    # Split on tool: and result: markers
    parts = re.split(r"(\[tool:[^\]]*\]\n(?:.*\n)*?(?=\[result:)|\[result:[^\]]*\]\n\n)", content, flags=re.DOTALL)
    for part in parts:
        if part.startswith("[tool:"):
            # Extract tool name and args
            header_match = re.match(r"\[tool: (\w+)\((.*?)\)\]", part)
            if header_match:
                tool_name, tool_args = header_match.group(1), header_match.group(2)
                body = part[header_match.end():].strip()
                st.markdown(
                    f'<div class="tool-call">'
                    f'<span class="tool-name">⬡ {tool_name}</span>'
                    f'<span style="color:#4a6570"> ({tool_args})</span>'
                    + (f'<div class="tool-result">{body}</div>' if body else "") +
                    f'</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(f'<div class="tool-call">{part.strip()}</div>', unsafe_allow_html=True)
        elif part.startswith("[result:"):
            result_body = re.sub(r"^\[result:[^\]]*\]\n", "", part).strip()
            st.markdown(
                f'<div class="tool-call" style="border-left-color:#1d6e68;opacity:0.8;">'
                f'<span style="color:#4a6570;font-size:0.68rem;">↳ result</span>'
                f'<div class="tool-result">{result_body}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        elif part.strip():
            st.markdown(part)


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        render_message_content(msg["content"])

# ---------------------------------------------------------------------------
# Input + streaming response
# ---------------------------------------------------------------------------

if prompt := st.chat_input("Ask about the MWFG engagement…"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        full_response = ""
        placeholder = st.empty()

        for token in st.session_state.agent.run(prompt):
            full_response += token
            # Live render — split and style tool blocks
            parts = re.split(r"(\[tool:[^\]]*\]\n(?:.*\n)*?(?=\[result:)|\[result:[^\]]*\]\n\n)", full_response, flags=re.DOTALL)
            rendered = ""
            for part in parts:
                if part.startswith("[tool:"):
                    header_match = re.match(r"\[tool: (\w+)\((.*?)\)\]", part)
                    if header_match:
                        tn, ta = header_match.group(1), header_match.group(2)
                        body = part[header_match.end():].strip()
                        rendered += (
                            f'\n<div class="tool-call">'
                            f'<span class="tool-name">⬡ {tn}</span>'
                            f'<span style="color:#4a6570"> ({ta})</span>'
                            + (f'<div class="tool-result">{body}</div>' if body else "") +
                            f'</div>\n'
                        )
                    else:
                        rendered += f'\n<div class="tool-call">{part.strip()}</div>\n'
                elif part.startswith("[result:"):
                    result_body = re.sub(r"^\[result:[^\]]*\]\n", "", part).strip()
                    rendered += (
                        f'\n<div class="tool-call" style="border-left-color:#1d6e68;opacity:0.8;">'
                        f'<span style="color:#4a6570;font-size:0.68rem;">↳ result</span>'
                        f'<div class="tool-result">{result_body}</div>'
                        f'</div>\n'
                    )
                else:
                    rendered += part
            placeholder.markdown(rendered, unsafe_allow_html=True)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
