
import json
import tempfile
import unittest
from pathlib import Path

from question_manager import (
    validate_question,
    add_question,
    load_questions,
    filter_questions,
    edit_question,
    get_question_stats
)


class TestRemainingSymbolicPaths(unittest.TestCase):

    def setUp(self):
        temporary_folder = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_folder.cleanup)

        self.file_path = Path(temporary_folder.name) / "questions.json"
        self.file_path.write_text("[]", encoding="utf-8")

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

    def save_questions(self, questions):
        self.file_path.write_text(
            json.dumps(questions),
            encoding="utf-8"
        )

    def test_validation_missing_fields_and_wrong_type(self):
        # P1: Input is not a dictionary
        with self.assertRaises(ValueError):
            validate_question([])

        # P2: A required field is missing
        missing_field = self.question.copy()
        del missing_field["options"]

        with self.assertRaises(ValueError):
            validate_question(missing_field)

    def test_filter_invalid_list_and_difficulty(self):
        # P1: Input is not a list
        with self.assertRaises(ValueError):
            filter_questions("Not a question list")

        # P3: Difficulty is invalid
        with self.assertRaises(ValueError):
            filter_questions(
                [self.question],
                difficulty="Extreme"
            )

    def test_add_invalid_question(self):
        # A1: Question fails validation
        invalid_question = {
            **self.question,
            "text": ""
        }

        with self.assertRaises(ValueError):
            add_question(
                invalid_question,
                str(self.file_path)
            )

        # Invalid question must not be saved
        self.assertEqual(
            load_questions(str(self.file_path)),
            []
        )

    def test_load_empty_and_invalid_question_bank(self):
        # L3: Empty JSON list
        self.save_questions([])

        self.assertEqual(
            load_questions(str(self.file_path)),
            []
        )

        # L2: A saved question is invalid
        invalid_question = {
            **self.question,
            "category": "History"
        }

        self.save_questions([invalid_question])

        with self.assertRaises(ValueError):
            load_questions(str(self.file_path))

    def test_edit_invalid_update_and_changed_id(self):
        self.save_questions([self.question])

        # E1: Updated question fails validation
        invalid_update = {
            **self.question,
            "text": ""
        }

        with self.assertRaises(ValueError):
            edit_question(
                "Q001",
                invalid_update,
                str(self.file_path)
            )

        # E2: Updated question ID does not match
        changed_id = {
            **self.question,
            "id": "Q002"
        }

        with self.assertRaises(ValueError):
            edit_question(
                "Q001",
                changed_id,
                str(self.file_path)
            )

        # Original question must remain unchanged
        self.assertEqual(
            load_questions(str(self.file_path)),
            [self.question]
        )

    def test_statistics_wrong_type_and_empty_bank(self):
        # S1: Input is not a list
        with self.assertRaises(ValueError):
            get_question_stats("invalid")

        # S3: Empty question bank
        result = get_question_stats([])

        self.assertEqual(result["total"], 0)
