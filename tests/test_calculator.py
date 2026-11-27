import unittest

from app.calculator import add, calculate, divide, multiply, subtract
from app.main import main


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_calculate_dispatch(self):
        self.assertEqual(calculate(6, "*", 7), 42)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "%", 2)

    def test_cli_success(self):
        self.assertEqual(main(["12", "+", "30"]), 0)

    def test_cli_error(self):
        self.assertEqual(main(["1", "/", "0"]), 1)


if __name__ == "__main__":
    unittest.main()
