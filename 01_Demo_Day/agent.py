"""
Minimal agent harness — a loop, some tools, and an LLM.
Inspired by av/mi and earendil-works/pi: keep it under 100 lines so
every part is explainable in a 5-minute presentation.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Generator

import litellm


@dataclass
class Tool:
    name: str
    description: str
    parameters: dict  # JSON Schema object
    handler: Callable[..., str]

    @property
    def schema(self) -> dict:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }


import os as _os

class Agent:
    def __init__(self, system_prompt: str, tools: list[Tool], model: str = _os.getenv("LLM_MODEL", "gpt-4o-mini")):
        self.model = model
        self.tools = {t.name: t for t in tools}
        self.history: list[dict] = [{"role": "system", "content": system_prompt}]

    def run(self, user_message: str) -> Generator[str, None, None]:
        """Stream the agent's response, executing tools as needed."""
        self.history.append({"role": "user", "content": user_message})

        while True:
            chunks = []
            tool_calls_acc: dict[int, dict] = {}

            _kwargs: dict = dict(
                model=self.model,
                messages=self.history,
                tools=list(self.tools[t].schema for t in self.tools),
                stream=True,
                max_tokens=2048,
            )
            if _os.getenv("LLM_API_BASE"):
                _kwargs["api_base"] = _os.getenv("LLM_API_BASE")
            for chunk in litellm.completion(**_kwargs):
                delta = chunk.choices[0].delta

                if delta.content:
                    yield delta.content
                    chunks.append(delta.content)

                if delta.tool_calls:
                    for tc in delta.tool_calls:
                        idx = tc.index
                        if idx not in tool_calls_acc:
                            tool_calls_acc[idx] = {
                                "id": tc.id or "",
                                "type": "function",
                                "function": {"name": tc.function.name or "", "arguments": ""},
                            }
                        if tc.id:
                            tool_calls_acc[idx]["id"] = tc.id
                        if tc.function.name:
                            tool_calls_acc[idx]["function"]["name"] = tc.function.name
                        if tc.function.arguments:
                            tool_calls_acc[idx]["function"]["arguments"] += tc.function.arguments

            if not tool_calls_acc:
                self.history.append({"role": "assistant", "content": "".join(chunks)})
                break

            tool_calls = list(tool_calls_acc.values())
            self.history.append({"role": "assistant", "content": "".join(chunks), "tool_calls": tool_calls})

            for tc in tool_calls:
                name = tc["function"]["name"]
                args = json.loads(tc["function"]["arguments"] or "{}")
                yield f"\n\n[tool: {name}({', '.join(f'{k}={v!r}' for k, v in args.items())})]\n"

                result = self.tools[name].handler(**args) if name in self.tools else f"Unknown tool: {name}"
                yield f"[result: {result[:200]}{'...' if len(result) > 200 else ''}]\n\n"

                self.history.append({
                    "role": "tool",
                    "tool_call_id": tc["id"],
                    "content": result,
                })

    def reset(self) -> None:
        self.history = [self.history[0]]  # keep system prompt
