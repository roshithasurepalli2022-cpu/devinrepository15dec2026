import math
import unittest

from exponential import exp, logarithm, nth_root, power, square_root


class TestPower(unittest.TestCase):
    def test_positive_exponent(self):
        self.assertEqual(power(2, 10), 1024)

    def test_zero_exponent(self):
        self.assertEqual(power(5, 0), 1)

    def test_negative_exponent(self):
        self.assertEqual(power(2, -2), 0.25)

    def test_negative_base(self):
        self.assertEqual(power(-2, 3), -8)

    def test_exponent_cap(self):
        with self.assertRaises(ValueError):
            power(2, 99999)

    def test_large_negative_exponent_allowed(self):
        self.assertEqual(power(2, -99999), 0.0)


class TestSquareRoot(unittest.TestCase):
    def test_perfect_square(self):
        self.assertEqual(square_root(16), 4)

    def test_zero(self):
        self.assertEqual(square_root(0), 0)

    def test_negative(self):
        with self.assertRaises(ValueError):
            square_root(-1)


class TestNthRoot(unittest.TestCase):
    def test_cube_root(self):
        self.assertAlmostEqual(nth_root(27, 3), 3)

    def test_odd_root_of_negative(self):
        self.assertAlmostEqual(nth_root(-8, 3), -2)

    def test_even_root_of_negative(self):
        with self.assertRaises(ValueError):
            nth_root(-16, 2)

    def test_zero_degree(self):
        with self.assertRaises(ValueError):
            nth_root(10, 0)


class TestExp(unittest.TestCase):
    def test_exp_one(self):
        self.assertAlmostEqual(exp(1), math.e)

    def test_exp_zero(self):
        self.assertEqual(exp(0), 1)


class TestLogarithm(unittest.TestCase):
    def test_natural_log(self):
        self.assertAlmostEqual(logarithm(math.e), 1)

    def test_base_10(self):
        self.assertAlmostEqual(logarithm(100, 10), 2)

    def test_base_2(self):
        self.assertAlmostEqual(logarithm(8, 2), 3)

    def test_non_positive_value(self):
        with self.assertRaises(ValueError):
            logarithm(0)
        with self.assertRaises(ValueError):
            logarithm(-5)

    def test_invalid_base(self):
        with self.assertRaises(ValueError):
            logarithm(10, 1)
        with self.assertRaises(ValueError):
            logarithm(10, -2)


if __name__ == "__main__":
    unittest.main()
