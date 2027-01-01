
import json
import tempfile
import unittest
from pathlib import Path

from question_manager import add_question


class TestAddQuestion(unittest.TestCase):

    def test_add_valid_question(self):
        with tempfile.TemporaryDirectory() as temporary_folder:
            file_path = Path(temporary_folder) / "questions.json"
            file_path.write_text("[]", encoding="utf-8")

            new_question = {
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

            result = add_question(new_question, str(file_path))

            with open(file_path, "r", encoding="utf-8") as file:
                saved_questions = json.load(file)

            self.assertEqual(result, new_question)
            self.assertEqual(len(saved_questions), 1)
            self.assertEqual(saved_questions[0]["id"], "Q003")
