import unittest
from main import implies


class TestSolution(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(implies(1, 0), 0)

    def test_case_2(self):
        self.assertEqual(implies(0, 0), 1)

    def test_case_3(self):
        self.assertEqual(implies(1, 1), 1)

    def test_case_4(self):
        self.assertEqual(implies(0, 1), 1)


if __name__ == "__main__":
    unittest.main()
