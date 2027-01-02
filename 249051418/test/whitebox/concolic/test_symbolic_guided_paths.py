
import json
import tempfile
import unittest
from pathlib import Path

from question_manager import (
    add_question,
    load_questions,
    filter_questions,
    edit_question,
    delete_question,
    get_question_stats
)


class TestSymbolicGuidedPaths(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)

        self.path = Path(folder.name) / "questions.json"
        self.path.write_text("[]", encoding="utf-8")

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

    def save_bank(self, data):
        self.path.write_text(
            json.dumps(data), encoding="utf-8"
        )

    def test_add_question_paths(self):
        result = add_question(self.question, str(self.path))
        self.assertEqual(result, self.question)

        with self.assertRaises(ValueError):
            add_question(self.question, str(self.path))

        self.assertEqual(
            load_questions(str(self.path)), [self.question]
        )

    def test_load_question_paths(self):
        self.save_bank([self.question])
        self.assertEqual(
            load_questions(str(self.path)), [self.question]
        )

        self.save_bank({"questions": [self.question]})

        with self.assertRaises(ValueError):
            load_questions(str(self.path))

    def test_filter_question_paths(self):
        second = {
            **self.question,
            "id": "Q002",
            "category": "Science",
            "difficulty": "Hard"
        }
        questions = [self.question, second]

        self.assertEqual(
            filter_questions(questions, category="Maths"),
            [self.question]
        )

        self.assertEqual(
            filter_questions(
                questions, category="Maths", difficulty="Hard"
            ),
            []
        )

        with self.assertRaises(ValueError):
            filter_questions(questions, category="History")

    def test_edit_question_paths(self):
        self.save_bank([self.question])
        updated = {
            **self.question,
            "text": "What is two plus two?"
        }

        result = edit_question("Q001", updated, str(self.path))
        self.assertEqual(result, updated)

        missing = {**updated, "id": "Q999"}

        with self.assertRaises(ValueError):
            edit_question("Q999", missing, str(self.path))

        self.assertEqual(
            load_questions(str(self.path)), [updated]
        )

    def test_delete_question_paths(self):
        self.save_bank([self.question])

        removed = delete_question("Q001", str(self.path))
        self.assertEqual(removed, self.question)

        with self.assertRaises(ValueError):
            delete_question("Q999", str(self.path))

        self.assertEqual(
            load_questions(str(self.path)), []
        )

    def test_question_stats_paths(self):
        result = get_question_stats([self.question])

        self.assertEqual(result["total"], 1)
        self.assertEqual(result["by_category"]["Maths"], 1)

        invalid = {**self.question, "difficulty": "Extreme"}

        with self.assertRaises(ValueError):
            get_question_stats([invalid])
