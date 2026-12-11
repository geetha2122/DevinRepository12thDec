import math

import pytest

from calculator.evaluator import EvaluationError
from calculator.exponential import (
    FUNCTIONS,
    cube,
    exp,
    power,
    root,
    sqrt,
    square,
)


class TestExp:
    def test_exp_zero(self):
        assert exp(0) == pytest.approx(1.0)

    def test_exp_one(self):
        assert exp(1) == pytest.approx(math.e)

    def test_exp_negative(self):
        assert exp(-1) == pytest.approx(1 / math.e)

    def test_exp_overflow_raises(self):
        with pytest.raises(EvaluationError, match="Result too large"):
            exp(1000)


class TestPower:
    def test_integer_exponent(self):
        assert power(2, 10) == 1024

    def test_negative_exponent(self):
        assert power(2, -2) == pytest.approx(0.25)

    def test_float_base(self):
        assert power(1.5, 2) == pytest.approx(2.25)

    def test_exponent_cap(self):
        with pytest.raises(EvaluationError, match="Exponent too large"):
            power(9, 9**9)

    def test_zero_to_negative_power(self):
        with pytest.raises(EvaluationError, match="Division by zero"):
            power(0, -1)

    def test_float_overflow(self):
        with pytest.raises(EvaluationError, match="Result too large"):
            power(1e308, 2)


class TestSqrt:
    def test_perfect_square(self):
        assert sqrt(9) == pytest.approx(3.0)

    def test_zero(self):
        assert sqrt(0) == 0.0

    def test_irrational(self):
        assert sqrt(2) == pytest.approx(math.sqrt(2))

    def test_negative_raises(self):
        with pytest.raises(EvaluationError, match="negative"):
            sqrt(-1)


class TestRoot:
    def test_cube_root(self):
        assert root(27, 3) == pytest.approx(3.0)

    def test_square_root(self):
        assert root(16, 2) == pytest.approx(4.0)

    def test_zero_n_raises(self):
        with pytest.raises(EvaluationError, match="Zeroth root"):
            root(8, 0)


class TestSquareCube:
    @pytest.mark.parametrize(
        "x,expected", [(4, 16), (-3, 9), (0, 0), (2.5, 6.25)]
    )
    def test_square(self, x, expected):
        assert square(x) == pytest.approx(expected)

    @pytest.mark.parametrize(
        "x,expected", [(3, 27), (-2, -8), (0, 0), (1.5, 3.375)]
    )
    def test_cube(self, x, expected):
        assert cube(x) == pytest.approx(expected)


class TestRegistry:
    def test_expected_functions_registered(self):
        assert set(FUNCTIONS) == {
            "exp",
            "pow",
            "sqrt",
            "root",
            "square",
            "cube",
        }

    def test_all_registered_are_callable(self):
        assert all(callable(f) for f in FUNCTIONS.values())
