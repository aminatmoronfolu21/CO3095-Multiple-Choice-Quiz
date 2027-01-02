
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from question_manager import load_questions, delete_question


class TestUS03US08Acceptance(unittest.TestCase):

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

    def test_us03_missing_file(self):
        # A missing question bank should not crash the application.
        self.assertEqual(
            load_questions(str(self.path)),
            []
        )

    def test_us03_invalid_json(self):
        # Incorrect JSON should produce a meaningful error.
        self.path.write_text(
            "{invalid json",
            encoding="utf-8"
        )

        with self.assertRaisesRegex(ValueError, "Invalid JSON"):
            load_questions(str(self.path))

    def test_us08_confirm_deletion(self):
        # Confirmed deletion should remove the selected question.
        self.path.write_text(
            json.dumps([self.question]),
            encoding="utf-8"
        )

        with patch("builtins.input", return_value="yes"):
            with patch("builtins.print"):
                result = delete_question(
                    "Q001",
                    str(self.path),
                    require_confirmation=True
                )

        self.assertEqual(result, self.question)
        self.assertEqual(load_questions(str(self.path)), [])

    def test_us08_cancel_deletion(self):
        # Cancelling must leave the question bank unchanged.
        self.path.write_text(
            json.dumps([self.question]),
            encoding="utf-8"
        )

        with patch("builtins.input", return_value="no"):
            with patch("builtins.print"):
                result = delete_question(
                    "Q001",
                    str(self.path),
                    require_confirmation=True
                )

        self.assertIsNone(result)
        self.assertEqual(
            load_questions(str(self.path)),
            [self.question]
        )

    def test_us08_unknown_question(self):
        # Unknown IDs must be rejected before confirmation.
        self.path.write_text(
            json.dumps([self.question]),
            encoding="utf-8"
        )

        with patch("builtins.input") as mock_input:
            with self.assertRaises(ValueError):
                delete_question(
                    "Q999",
                    str(self.path),
                    require_confirmation=True
                )

            mock_input.assert_not_called()

        self.assertEqual(
            load_questions(str(self.path)),
            [self.question]
        )


if __name__ == "__main__":
    unittest.main()
