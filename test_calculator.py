import unittest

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


if __name__ == "__main__":
    unittest.main()
