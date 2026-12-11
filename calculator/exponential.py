"""Exponential functions for the calculator.

These functions are whitelisted for use in expressions evaluated by
:func:`calculator.evaluator.evaluate` — e.g. ``exp(2)``, ``sqrt(9)`` or
``root(27, 3)``.

Each raises :class:`EvaluationError` on domain errors, matching the
evaluator's own error contract. Result validation (non-finite, complex,
oversized) happens in :func:`evaluator._check_result`.
"""

import math
import operator

from .evaluator import EvaluationError

_MAX_POW_EXP = 1_000  # mirrors the evaluator's cap on integer exponents


def exp(x):
    """Return ``e ** x``."""
    try:
        return math.exp(x)
    except OverflowError as exc:
        raise EvaluationError("Result too large") from exc


def power(base, exponent):
    """Return ``base ** exponent`` — same bounds as the ``**`` operator."""
    if (
        isinstance(base, int)
        and isinstance(exponent, int)
        and abs(exponent) > _MAX_POW_EXP
    ):
        raise EvaluationError("Exponent too large")
    try:
        return operator.pow(base, exponent)
    except ZeroDivisionError as exc:
        raise EvaluationError("Division by zero") from exc
    except OverflowError as exc:
        raise EvaluationError("Result too large") from exc


def sqrt(x):
    """Return the square root of ``x``; ``x`` must be non-negative."""
    if x < 0:
        raise EvaluationError("Square root of negative value")
    return math.sqrt(x)


def root(x, n):
    """Return the ``n``-th root of ``x``, i.e. ``x ** (1 / n)``."""
    if n == 0:
        raise EvaluationError("Zeroth root is undefined")
    return power(x, 1 / n)


def square(x):
    """Return ``x ** 2``."""
    return x * x


def cube(x):
    """Return ``x ** 3``."""
    return x * x * x


FUNCTIONS = {
    "exp": exp,
    "pow": power,
    "sqrt": sqrt,
    "root": root,
    "square": square,
    "cube": cube,
}
