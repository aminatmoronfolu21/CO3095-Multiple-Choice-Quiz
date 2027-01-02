
import json
import tempfile
import unittest
from pathlib import Path

from question_manager import edit_question, delete_question


class TestEditDeleteQuestions(unittest.TestCase):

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

        self.path.write_text(
            json.dumps([self.question]),
            encoding="utf-8"
        )

    def saved_questions(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def test_edit_question(self):
        updated = {**self.question, "text": "What is 3 + 3?"}

        result = edit_question("Q001", updated, str(self.path))

        self.assertEqual(result, updated)
        self.assertEqual(self.saved_questions(), [updated])

    def test_edit_second_question(self):
        second = {**self.question, "id": "Q002"}
        updated = {**second, "text": "What is 3 + 3?"}

        self.path.write_text(
            json.dumps([self.question, second]),
            encoding="utf-8"
        )

        edit_question("Q002", updated, str(self.path))

        self.assertEqual(
            self.saved_questions(),
            [self.question, updated]
        )

    def test_reject_invalid_edits(self):
        cases = [
            ("Unknown ID", "Q999", {**self.question, "id": "Q999"}),
            ("Changed ID", "Q001", {**self.question, "id": "Q002"}),
            ("Empty text", "Q001", {**self.question, "text": ""})
        ]

        for name, question_id, updated in cases:
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    edit_question(question_id, updated, str(self.path))

                self.assertEqual(self.saved_questions(), [self.question])

    def test_delete_question(self):
        removed = delete_question("Q001", str(self.path))

        self.assertEqual(removed, self.question)
        self.assertEqual(self.saved_questions(), [])

    def test_reject_unknown_delete(self):
        with self.assertRaises(ValueError):
            delete_question("Q999", str(self.path))

        self.assertEqual(self.saved_questions(), [self.question])
