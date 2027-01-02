
import unittest

from question_manager import filter_questions


class TestBranchCoverage(unittest.TestCase):

    def setUp(self):
        self.questions = [
            {"id": "Q001", "category": "Maths", "difficulty": "Easy"},
            {"id": "Q002", "category": "Science", "difficulty": "Medium"},
            {"id": "Q003", "category": "Maths", "difficulty": "Hard"}
        ]

    def test_filter_decision_paths(self):
        cases = [
            (None, None, ["Q001", "Q002", "Q003"]),
            ("Maths", None, ["Q001", "Q003"]),
            (None, "Medium", ["Q002"]),
            ("Maths", "Hard", ["Q003"]),
            ("Science", "Hard", [])
        ]

        for category, difficulty, expected in cases:
            with self.subTest(category=category, difficulty=difficulty):
                result = filter_questions(
                    self.questions, category, difficulty
                )

                actual = [question["id"] for question in result]
                self.assertEqual(actual, expected)

    def test_filter_error_branches(self):
        cases = [
            ("Not a list", None, None),
            (self.questions, "History", None),
            (self.questions, None, "Extreme")
        ]

        for questions, category, difficulty in cases:
            with self.subTest(category=category, difficulty=difficulty):
                with self.assertRaises(ValueError):
                    filter_questions(questions, category, difficulty)
