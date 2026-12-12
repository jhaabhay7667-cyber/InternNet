
import unittest

from number_analysis import (
    is_even,
    is_prime,
    calculate_factorial,
    analyze_numbers
)


class TestNumberAnalysis(unittest.TestCase):

    def test_even_number(self):
        self.assertTrue(is_even(10))

    def test_odd_number(self):
        self.assertFalse(is_even(7))

    def test_prime_number(self):
        self.assertTrue(is_prime(7))

    def test_non_prime_number(self):
        self.assertFalse(is_prime(10))

    def test_negative_prime_number(self):
        self.assertFalse(is_prime(-5))

    def test_factorial(self):
        self.assertEqual(calculate_factorial(5), 120)

    def test_factorial_of_zero(self):
        self.assertEqual(calculate_factorial(0), 1)

    def test_negative_factorial(self):
        with self.assertRaises(ValueError):
            calculate_factorial(-3)

    def test_number_analysis(self):
        result = analyze_numbers([10, 20, 30, 20])

        self.assertEqual(result[0], 30)
        self.assertEqual(result[1], 10)
        self.assertEqual(result[2], 20)
        self.assertEqual(result[3], [10, 20, 30])

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            analyze_numbers([])


if __name__ == "__main__":
    unittest.main()
