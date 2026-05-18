"""
Skill: calculate
Safely evaluates numeric expressions.
"""
import ast

SKILL_META = {
    "name": "calculate",
    "description": "Evaluate a safe numeric math expression. Use for budget calculations, percentages, and projections.",
    "version": "1.0.0",
    "parameters": {
        "type": "object",
        "properties": {
            "expression": {"type": "string", "description": "A numeric expression, e.g. '4.2 * 0.127'"},
        },
        "required": ["expression"],
    },
}

_ALLOWED = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant,
            ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.Mod, ast.USub, ast.UAdd)


def run(expression: str) -> str:
    try:
        tree = ast.parse(expression, mode="eval")
        for node in ast.walk(tree):
            if not isinstance(node, _ALLOWED):
                return f"Unsafe expression: {expression}"
        return str(eval(compile(tree, "<string>", "eval")))  # noqa: S307
    except Exception as e:
        return f"Error: {e}"
