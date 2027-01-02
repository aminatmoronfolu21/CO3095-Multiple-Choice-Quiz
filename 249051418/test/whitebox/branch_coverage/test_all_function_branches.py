
"""White-box branch tests for all Question Management functions."""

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
    delete_question,
    get_question_stats
)


class TestAllFunctionBranches(unittest.TestCase):

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)

        self.path = Path(temporary.name) / "questions.json"
        self.write([])

        self.q = {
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

    def write(self, data):
        self.path.write_text(
            json.dumps(data),
            encoding="utf-8"
        )

    def test_validate_each_decision_outcome(self):
        # Explore valid and invalid outcomes of validation conditions.
        self.assertTrue(validate_question(self.q))

        invalid_values = [
            None,
            {
                k: v
                for k, v in self.q.items()
                if k != "id"
            },
            {**self.q, "id": ""},
            {**self.q, "id": None},
            {**self.q, "text": ""},
            {**self.q, "text": None},
            {**self.q, "options": "invalid"},
            {
                **self.q,
                "options": {
                    "A": "3",
                    "B": "4",
                    "C": "5"
                }
            },
            {
                **self.q,
                "options": {
                    "A": "3",
                    "B": "4",
                    "C": "5",
                    "D": ""
                }
            },
            {
                **self.q,
                "options": {
                    "A": "3",
                    "B": "4",
                    "C": "5",
                    "D": None
                }
            },
            {**self.q, "correct_answer": "X"},
            {**self.q, "category": "History"},
            {**self.q, "difficulty": "Extreme"}
        ]

        for candidate in invalid_values:
            with self.subTest(candidate=candidate):
                with self.assertRaises(ValueError):
                    validate_question(candidate)

    def test_add_duplicate_and_invalid_branches(self):
        # Valid add, duplicate ID and invalid question branches.
        self.assertEqual(
            add_question(self.q, str(self.path)),
            self.q
        )

        with self.assertRaises(ValueError):
            add_question(self.q, str(self.path))

        with self.assertRaises(ValueError):
            add_question(
                {
                    **self.q,
                    "id": "Q002",
                    "difficulty": "Extreme"
                },
                str(self.path)
            )

    def test_load_list_empty_invalid_record_branches(self):
        # Empty, populated, incorrect structure and invalid record.
        self.assertEqual(
            load_questions(str(self.path)),
            []
        )

        self.write([self.q])

        self.assertEqual(
            load_questions(str(self.path)),
            [self.q]
        )

        self.write({"question": self.q})

        with self.assertRaises(ValueError):
            load_questions(str(self.path))

        self.write([
            {**self.q, "category": "History"}
        ])

        with self.assertRaises(ValueError):
            load_questions(str(self.path))

    def test_filter_category_difficulty_match_and_skip_branches(self):
        q2 = {
            **self.q,
            "id": "Q002",
            "category": "Science",
            "difficulty": "Hard"
        }

        data = [self.q, q2]

        # Cover matching, skipping and invalid filter decisions.
        self.assertEqual(
            filter_questions(data),
            data
        )

        self.assertEqual(
            filter_questions(data, category="Maths"),
            [self.q]
        )

        self.assertEqual(
            filter_questions(data, difficulty="Hard"),
            [q2]
        )

        self.assertEqual(
            filter_questions(
                data,
                category="Maths",
                difficulty="Hard"
            ),
            []
        )

        self.assertEqual(
            filter_questions(
                data,
                category="Science",
                difficulty="Hard"
            ),
            [q2]
        )

        self.assertEqual(filter_questions([]), [])

        with self.assertRaises(ValueError):
            filter_questions(3)

        with self.assertRaises(ValueError):
            filter_questions(data, category="History")

        with self.assertRaises(ValueError):
            filter_questions(data, difficulty="Extreme")

    def test_edit_match_no_match_changed_id_and_invalid_branches(self):
        self.write([self.q])

        changed = {
            **self.q,
            "text": "Updated question?"
        }

        self.assertEqual(
            edit_question(
                "Q001",
                changed,
                str(self.path)
            ),
            changed
        )

        with self.assertRaises(ValueError):
            edit_question(
                "Q001",
                {**changed, "id": "Q002"},
                str(self.path)
            )

        with self.assertRaises(ValueError):
            edit_question(
                "Q001",
                {**changed, "correct_answer": "Z"},
                str(self.path)
            )

        with self.assertRaises(ValueError):
            edit_question(
                "Q999",
                {**changed, "id": "Q999"},
                str(self.path)
            )

    def test_delete_match_and_no_match_branches(self):
        self.write([self.q])

        self.assertEqual(
            delete_question(
                "Q001",
                str(self.path)
            ),
            self.q
        )

        with self.assertRaises(ValueError):
            delete_question(
                "Q001",
                str(self.path)
            )

    def test_stats_zero_valid_invalid_branches(self):
        self.assertEqual(
            get_question_stats([])["total"],
            0
        )

        self.assertEqual(
            get_question_stats([self.q])["total"],
            1
        )

        with self.assertRaises(ValueError):
            get_question_stats(None)

        with self.assertRaises(ValueError):
            get_question_stats([
                {**self.q, "category": "History"}
            ])
