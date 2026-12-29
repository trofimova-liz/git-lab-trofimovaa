import unittest
from main import gcd


class TestSolution(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(gcd(48, 18), 6)

    def test_case_2(self):
        self.assertEqual(gcd(-8, 0), 8)

    def test_case_3(self):
        self.assertEqual(gcd(17, 5), 1)


if __name__ == "__main__":
    unittest.main()
