import unittest
from app import multiply

class TestMultiplication(unittest.TestCase):

    def test_multiplication(self):
        self.assertEqual(multiply(10, 20), 200)

    def test_multiplication_by_zero(self):
        self.assertEqual(multiply(5, 0), 0)

    def test_negative_numbers(self):
        self.assertEqual(multiply(-5, 4), -20)

if __name__ == "__main__":
    unittest.main()
