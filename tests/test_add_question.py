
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

    def test_existing_questions_are_preserved(self):
        with tempfile.TemporaryDirectory() as temporary_folder:
            file_path = Path(temporary_folder) / "questions.json"

            existing_question = {
                "id": "Q010",
                "text": "What is 5 + 5?",
                "options": {
                    "A": "8",
                    "B": "9",
                    "C": "10",
                    "D": "11"
                },
                "correct_answer": "C",
                "category": "Maths",
                "difficulty": "Easy"
            }

            new_question = {
                "id": "Q011",
                "text": "Which planet is closest to the Sun?",
                "options": {
                    "A": "Venus",
                    "B": "Mercury",
                    "C": "Earth",
                    "D": "Mars"
                },
                "correct_answer": "B",
                "category": "Science",
                "difficulty": "Easy"
            }

            file_path.write_text(
                json.dumps([existing_question]),
                encoding="utf-8"
            )

            add_question(new_question, str(file_path))

            with open(file_path, "r", encoding="utf-8") as file:
                saved_questions = json.load(file)

            self.assertEqual(len(saved_questions), 2)
            self.assertEqual(saved_questions[0], existing_question)
            self.assertEqual(saved_questions[1], new_question)
