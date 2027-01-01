
import json
import tempfile
import unittest
from pathlib import Path

from question_manager import load_questions


class TestLoadQuestions(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "questions.json"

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

    def save_bank(self, questions):
        self.path.write_text(json.dumps(questions), encoding="utf-8")

    def test_load_valid_questions(self):
        self.save_bank([self.question])
        self.assertEqual(load_questions(str(self.path)), [self.question])

    def test_load_empty_bank(self):
        self.save_bank([])
        self.assertEqual(load_questions(str(self.path)), [])

    def test_reject_invalid_bank_structure(self):
        self.save_bank({"questions": [self.question]})

        with self.assertRaises(ValueError):
            load_questions(str(self.path))

    def test_reject_invalid_saved_question(self):
        invalid = {**self.question, "difficulty": "Extreme"}
        self.save_bank([invalid])

        with self.assertRaises(ValueError):
            load_questions(str(self.path))
