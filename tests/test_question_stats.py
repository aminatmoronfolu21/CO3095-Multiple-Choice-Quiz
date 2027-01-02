
import unittest

from question_manager import get_question_stats


class TestQuestionStats(unittest.TestCase):

    def setUp(self):
        self.question = {
            "id": "Q001",
            "text": "What is 2 + 2?",
            "options": {
                "A": "3",
                "B": "4",
                "C": "5",
                "D": "6"
            },
            "correct_answer": "B",
            "category": "Maths",
            "difficulty": "Easy"
        }

    def test_count_questions(self):
        second_question = {
            **self.question,
            "id": "Q002",
            "category": "Science",
            "difficulty": "Hard"
        }

        result = get_question_stats([self.question, second_question])

        self.assertEqual(result["total"], 2)
        self.assertEqual(result["by_category"]["Maths"], 1)
        self.assertEqual(result["by_category"]["Science"], 1)
        self.assertEqual(result["by_difficulty"]["Easy"], 1)
        self.assertEqual(result["by_difficulty"]["Hard"], 1)

    def test_empty_question_bank(self):
        result = get_question_stats([])

        self.assertEqual(result["total"], 0)
        self.assertEqual(sum(result["by_category"].values()), 0)
        self.assertEqual(sum(result["by_difficulty"].values()), 0)

    def test_reject_invalid_input(self):
        invalid_cases = [
            "Not a list",
            [{**self.question, "text": ""}]
        ]

        for invalid in invalid_cases:
            with self.subTest(input=invalid):
                with self.assertRaises(ValueError):
                    get_question_stats(invalid)
