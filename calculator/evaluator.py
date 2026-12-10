"""Safe arithmetic expression evaluator.

Parses expressions with the :mod:`ast` module instead of ``eval`` so that
only a whitelisted set of numeric operations can be performed.
"""

import ast
import operator

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


class EvaluationError(ValueError):
    """Raised when an expression cannot be evaluated."""


def evaluate(expression: str):
    """Evaluate an arithmetic expression and return the numeric result.

    Supports ``+``, ``-``, ``*``, ``/``, ``//``, ``%``, ``**``, unary
    ``+``/``-`` and parentheses.

    Raises:
        EvaluationError: if the expression is empty, malformed, uses an
            unsupported operation, or divides by zero.
    """
    if not expression or not expression.strip():
        raise EvaluationError("Empty expression")
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise EvaluationError(f"Invalid expression: {expression!r}") from exc
    return _eval_node(tree.body)


def format_result(value) -> str:
    """Format a numeric result for display.

    Uses 12 significant digits to hide floating-point noise such as
    ``0.1 + 0.2 -> 0.30000000000000004``.
    """
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return f"{value:.12g}"


def _eval_node(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise EvaluationError(f"Unsupported literal: {node.value!r}")
        return node.value
    if isinstance(node, ast.BinOp):
        op = _BIN_OPS.get(type(node.op))
        if op is None:
            raise EvaluationError(
                f"Unsupported operator: {type(node.op).__name__}"
            )
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        try:
            return op(left, right)
        except ZeroDivisionError as exc:
            raise EvaluationError("Division by zero") from exc
        except OverflowError as exc:
            raise EvaluationError("Result too large") from exc
    if isinstance(node, ast.UnaryOp):
        op = _UNARY_OPS.get(type(node.op))
        if op is None:
            raise EvaluationError(
                f"Unsupported operator: {type(node.op).__name__}"
            )
        return op(_eval_node(node.operand))
    raise EvaluationError(f"Unsupported expression: {type(node).__name__}")
