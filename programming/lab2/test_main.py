import unittest
from main import median


class TestSolution(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(median([8, 1, 3, 5]), 4.0)

    def test_case_2(self):
        self.assertEqual(median([4]), 4)

    def test_case_3(self):
        self.assertEqual(median([2, -1, 0]), 0)


if __name__ == "__main__":
    unittest.main()
