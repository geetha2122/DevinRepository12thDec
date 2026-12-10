import unittest

from calculator.evaluator import EvaluationError, evaluate, format_result


class TestEvaluate(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(evaluate("2 + 3"), 5)
        self.assertEqual(evaluate("10 - 4"), 6)
        self.assertEqual(evaluate("3 * 4"), 12)
        self.assertEqual(evaluate("8 / 2"), 4)

    def test_operator_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)
        self.assertEqual(evaluate("2 ** 3 ** 2"), 512)

    def test_other_operators(self):
        self.assertEqual(evaluate("7 // 2"), 3)
        self.assertEqual(evaluate("7 % 2"), 1)
        self.assertEqual(evaluate("2 ** 10"), 1024)

    def test_unary_operators(self):
        self.assertEqual(evaluate("-5"), -5)
        self.assertEqual(evaluate("+-5"), -5)
        self.assertEqual(evaluate("--5"), 5)
        self.assertEqual(evaluate("3 * -2"), -6)

    def test_floats_and_decimals(self):
        self.assertAlmostEqual(evaluate("0.1 + 0.2"), 0.3)
        self.assertAlmostEqual(evaluate("1.5 * 2"), 3.0)

    def test_empty_expression(self):
        with self.assertRaises(EvaluationError):
            evaluate("")
        with self.assertRaises(EvaluationError):
            evaluate("   ")

    def test_invalid_syntax(self):
        with self.assertRaises(EvaluationError):
            evaluate("2 +")
        with self.assertRaises(EvaluationError):
            evaluate("abc")

    def test_division_by_zero(self):
        with self.assertRaises(EvaluationError) as ctx:
            evaluate("1 / 0")
        self.assertIn("Division by zero", str(ctx.exception))

    def test_unsupported_operations_rejected(self):
        for expression in [
            "__import__('os').system('echo hi')",
            "open('x')",
            "[1, 2, 3]",
            "x + 1",
            "True and False",
            "1 if True else 2",
        ]:
            with self.assertRaises(EvaluationError, msg=expression):
                evaluate(expression)


class TestFormatResult(unittest.TestCase):
    def test_integral_float_shown_as_int(self):
        self.assertEqual(format_result(4.0), "4")

    def test_float_noise_removed(self):
        self.assertEqual(format_result(0.1 + 0.2), "0.3")

    def test_int_passthrough(self):
        self.assertEqual(format_result(42), "42")


if __name__ == "__main__":
    unittest.main()
