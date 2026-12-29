import unittest
from main import count_words


class TestSolution(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(count_words('Код, код! Тест.'), {'код': 2, 'тест': 1})

    def test_case_2(self):
        self.assertEqual(count_words(''), {})

    def test_case_3(self):
        self.assertEqual(count_words('Ёж ёж'), {'ёж': 2})


if __name__ == "__main__":
    unittest.main()
