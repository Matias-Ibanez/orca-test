import math
import unittest

import calculator
from calculator import add, divide, multiply, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(7, 3), 10)
        self.assertEqual(add(-7, -3), -10)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_subtract(self):
        self.assertEqual(subtract(7, 3), 4)
        self.assertEqual(subtract(-7, -3), -4)
        self.assertAlmostEqual(subtract(0.3, 0.1), 0.2)

    def test_multiply(self):
        self.assertEqual(multiply(7, 3), 21)
        self.assertEqual(multiply(-7, 3), -21)
        self.assertAlmostEqual(multiply(1.2, 0.3), 0.36)

    def test_divide(self):
        self.assertEqual(divide(7, 2), 3.5)
        self.assertEqual(divide(-7, 2), -3.5)
        self.assertAlmostEqual(divide(0.3, 0.2), 1.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(7, 0)


class TestCalculatorV2(unittest.TestCase):
    def test_power_matches_math_pow(self):
        for base, exponent in [(2, 3), (-2, 3), (9, 0.5), (2, -3), (0, 0)]:
            with self.subTest(base=base, exponent=exponent):
                result = calculator.power(base, exponent)
                self.assertIsInstance(result, float)
                self.assertEqual(result, math.pow(base, exponent))

    def test_power_domain_errors(self):
        for base, exponent in [(-4, 0.5), (0, -1)]:
            with self.subTest(base=base, exponent=exponent):
                with self.assertRaises(ValueError):
                    calculator.power(base, exponent)

    def test_power_overflow(self):
        with self.assertRaises(OverflowError):
            calculator.power(10.0, 1000.0)

    def test_sqrt_matches_math_sqrt(self):
        for operand in [0, 2, 2.25, 16]:
            with self.subTest(operand=operand):
                result = calculator.sqrt(operand)
                self.assertIsInstance(result, float)
                self.assertEqual(result, math.sqrt(operand))

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            calculator.sqrt(-1)

    def test_modulo_matches_percent(self):
        for dividend, divisor in [(7, 3), (-7, 3), (7, -3), (7.5, 2.0), (6, 3)]:
            with self.subTest(dividend=dividend, divisor=divisor):
                self.assertEqual(calculator.modulo(dividend, divisor), dividend % divisor)

    def test_modulo_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.modulo(7, 0)


if __name__ == "__main__":
    unittest.main()
