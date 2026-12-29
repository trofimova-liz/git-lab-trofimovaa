import unittest
from main import convert


class TestSolution(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(convert(42, 2), '101010')

    def test_case_2(self):
        self.assertEqual(convert(0, 8), '0')

    def test_case_3(self):
        self.assertEqual(convert(-255, 16), '-FF')


if __name__ == "__main__":
    unittest.main()
