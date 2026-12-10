"""Command-line interface for the calculator app."""

from .evaluator import EvaluationError, evaluate, format_result

_PROMPT = "calc> "
_HELP = """\
Calculator — type an arithmetic expression and press Enter.
Supported: + - * / // % ** parentheses, unary +/-
Commands: 'help' shows this message, 'quit' or 'exit' leaves.
"""


def evaluate_one(expression: str) -> int:
    """Evaluate a single expression and print the result."""
    try:
        print(format_result(evaluate(expression)))
    except EvaluationError as exc:
        print(f"Error: {exc}")
        return 1
    return 0


def main() -> int:
    """Run the interactive calculator REPL."""
    print(_HELP)
    while True:
        try:
            expression = input(_PROMPT).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if not expression:
            continue
        if expression.lower() in {"quit", "exit", "q"}:
            return 0
        if expression.lower() == "help":
            print(_HELP)
            continue
        evaluate_one(expression)
