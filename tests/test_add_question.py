
import json
import tempfile
import unittest
from pathlib import Path

from question_manager import add_question


class TestAddQuestion(unittest.TestCase):

    def setUp(self):
        temporary_folder = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_folder.cleanup)

        self.file_path = Path(temporary_folder.name) / "questions.json"
        self.file_path.write_text("[]", encoding="utf-8")

        self.question = {
            "id": "Q003",
            "text": "What is the capital of Nigeria?",
            "options": {
                "A": "Lagos",
                "B": "Abuja",
                "C": "Ibadan",
                "D": "Kano"
            },
            "correct_answer": "B",
            "category": "General Knowledge",
            "difficulty": "Easy"
        }

    def saved_questions(self):
        return json.loads(self.file_path.read_text(encoding="utf-8"))

    def test_add_valid_question(self):
        result = add_question(self.question, str(self.file_path))

        self.assertEqual(result, self.question)
        self.assertEqual(self.saved_questions(), [self.question])

    def test_existing_questions_are_preserved(self):
        existing_question = {**self.question, "id": "Q010"}

        self.file_path.write_text(
            json.dumps([existing_question]),
            encoding="utf-8"
        )

        add_question(self.question, str(self.file_path))

        self.assertEqual(
            self.saved_questions(),
            [existing_question, self.question]
        )

    def test_reject_empty_question_text(self):
        invalid_question = {**self.question, "text": ""}

        with self.assertRaises(ValueError):
            add_question(invalid_question, str(self.file_path))

        self.assertEqual(self.saved_questions(), [])

    def test_reject_invalid_questions(self):
        invalid_cases = {
            "Empty ID": {**self.question, "id": ""},
            "Spaces instead of text": {**self.question, "text": "   "},
            "Invalid answer": {**self.question, "correct_answer": "E"},
            "Invalid category": {**self.question, "category": "History"},
            "Invalid difficulty": {**self.question, "difficulty": "Extreme"},
            "Missing field": {
                key: value for key, value in self.question.items()
                if key != "category"
            },
            "Missing option D": {
                **self.question,
                "options": {"A": "1", "B": "2", "C": "3"}
            },
            "Empty option": {
                **self.question,
                "options": {"A": "1", "B": "2", "C": "3", "D": ""}
            }
        }

        for name, invalid_question in invalid_cases.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    add_question(invalid_question, str(self.file_path))

                self.assertEqual(self.saved_questions(), [])


    def test_reject_duplicate_id(self):
        add_question(self.question, str(self.file_path))

        with self.assertRaises(ValueError):
            add_question(self.question, str(self.file_path))

        self.assertEqual(self.saved_questions(), [self.question])


    def test_reject_non_dictionary_question(self):
        with self.assertRaises(ValueError):
            add_question("not a dictionary", str(self.file_path))

        self.assertEqual(self.saved_questions(), [])
