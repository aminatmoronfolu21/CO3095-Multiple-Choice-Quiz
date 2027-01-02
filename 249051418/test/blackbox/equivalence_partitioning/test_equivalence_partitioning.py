
import unittest

from question_manager import validate_question


class TestEquivalencePartitioning(unittest.TestCase):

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

    def test_valid_question_partition(self):
        self.assertTrue(validate_question(self.question))

    def test_invalid_question_partitions(self):
        cases = {
            "Empty text": {**self.question, "text": ""},
            "Invalid answer": {**self.question, "correct_answer": "E"},
            "Invalid category": {**self.question, "category": "History"},
            "Invalid difficulty": {**self.question, "difficulty": "Extreme"},
            "Missing option": {
                **self.question,
                "options": {"A": "3", "B": "4", "C": "5"}
            }
        }

        for name, question in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    validate_question(question)
