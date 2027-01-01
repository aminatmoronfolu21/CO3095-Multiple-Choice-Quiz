
import unittest

from question_manager import filter_questions


class TestFilterQuestions(unittest.TestCase):

    def setUp(self):
        self.questions = [
            {"id": "Q001", "category": "Maths", "difficulty": "Easy"},
            {"id": "Q002", "category": "Science", "difficulty": "Medium"},
            {"id": "Q003", "category": "Maths", "difficulty": "Hard"}
        ]

    def test_filtering_scenarios(self):
        scenarios = {
            "No filters": (None, None, ["Q001", "Q002", "Q003"]),
            "Category only": ("Maths", None, ["Q001", "Q003"]),
            "Difficulty only": (None, "Medium", ["Q002"]),
            "Both filters": ("Maths", "Hard", ["Q003"]),
            "No matching questions": ("Science", "Hard", [])
        }

        for name, (category, difficulty, expected_ids) in scenarios.items():
            with self.subTest(case=name):
                result = filter_questions(
                    self.questions, category, difficulty
                )

                actual_ids = [question["id"] for question in result]
                self.assertEqual(actual_ids, expected_ids)

    def test_reject_invalid_filters(self):
        invalid_cases = [
            ("Invalid category", self.questions, "History", None),
            ("Invalid difficulty", self.questions, None, "Extreme"),
            ("Invalid question list", "Not a list", None, None)
        ]

        for name, questions, category, difficulty in invalid_cases:
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    filter_questions(questions, category, difficulty)
