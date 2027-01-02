
import unittest

from question_manager import validate_question


class TestConcolicValidation(unittest.TestCase):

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

    def test_valid_path(self):
        result = validate_question(self.question)
        self.assertTrue(result)

    def test_negate_text_condition(self):
        modified = {**self.question, "text": ""}

        with self.assertRaisesRegex(ValueError, "Question text cannot be empty"):
            validate_question(modified)

    def test_negate_category_condition(self):
        modified = {**self.question, "category": "History"}

        with self.assertRaisesRegex(ValueError, "Invalid question category"):
            validate_question(modified)
