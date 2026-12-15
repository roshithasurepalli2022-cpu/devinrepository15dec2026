import unittest

from calculator import _format, calculate


class TestCalculate(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("2 + 3"), 5)

    def test_subtraction(self):
        self.assertEqual(calculate("10 - 4"), 6)

    def test_multiplication(self):
        self.assertEqual(calculate("6 * 7"), 42)

    def test_division(self):
        self.assertEqual(calculate("10 / 4"), 2.5)

    def test_floor_division(self):
        self.assertEqual(calculate("10 // 4"), 2)

    def test_modulo(self):
        self.assertEqual(calculate("10 % 3"), 1)

    def test_power(self):
        self.assertEqual(calculate("2 ** 10"), 1024)

    def test_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_parentheses(self):
        self.assertEqual(calculate("(2 + 3) * 4"), 20)

    def test_unary_minus(self):
        self.assertEqual(calculate("-5 + 2"), -3)
        self.assertEqual(calculate("-(3 + 1)"), -4)

    def test_unary_plus(self):
        self.assertEqual(calculate("+5"), 5)

    def test_floats(self):
        self.assertAlmostEqual(calculate("0.1 + 0.2"), 0.3)

    def test_whitespace_and_tabs(self):
        self.assertEqual(calculate("  1\t+\t2  "), 3)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("1 / 0")

    def test_modulo_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("1 % 0")

    def test_empty_expression(self):
        with self.assertRaises(ValueError):
            calculate("")

    def test_invalid_syntax(self):
        with self.assertRaises(ValueError):
            calculate("2 +")
        with self.assertRaises(ValueError):
            calculate("hello")

    def test_rejects_names_and_calls(self):
        with self.assertRaises(ValueError):
            calculate("print(1)")
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('id')")

    def test_rejects_non_numeric_constants(self):
        with self.assertRaises(ValueError):
            calculate("'a' + 'b'")
        with self.assertRaises(ValueError):
            calculate("True + 1")

    def test_rejects_unsupported_operators(self):
        with self.assertRaises(ValueError):
            calculate("1 << 2")
        with self.assertRaises(ValueError):
            calculate("1 & 2")

    def test_exponent_cap(self):
        with self.assertRaises(ValueError):
            calculate("2 ** 99999")


class TestFormat(unittest.TestCase):
    def test_whole_float_becomes_int(self):
        self.assertEqual(_format(4.0), 4)

    def test_regular_float_unchanged(self):
        self.assertEqual(_format(2.5), 2.5)

    def test_int_unchanged(self):
        self.assertEqual(_format(7), 7)


if __name__ == "__main__":
    unittest.main()
