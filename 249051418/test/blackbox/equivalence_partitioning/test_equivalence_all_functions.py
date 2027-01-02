
"""Equivalence partitioning tests for all Question Management functions."""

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


class TestEquivalenceAllFunctions(unittest.TestCase):

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)

        self.path = Path(directory.name) / "questions.json"
        self.write_bank([])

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

    def write_bank(self, data):
        self.path.write_text(
            json.dumps(data),
            encoding="utf-8"
        )

    def test_validate_valid_partition(self):
        # Valid partition: all required values are valid.
        self.assertTrue(validate_question(self.question))

    def test_validate_invalid_partitions(self):
        # Invalid partitions: different input requirements are violated.
        cases = [
            ("not a dictionary", []),
            (
                "missing required field",
                {
                    k: v
                    for k, v in self.question.items()
                    if k != "text"
                }
            ),
            ("empty identifier", {**self.question, "id": ""}),
            ("non-string identifier", {**self.question, "id": 123}),
            ("empty question text", {**self.question, "text": ""}),
            ("non-string text", {**self.question, "text": 5}),
            ("options not dictionary", {**self.question, "options": []}),
            (
                "missing option D",
                {
                    **self.question,
                    "options": {"A": "3", "B": "4", "C": "5"}
                }
            ),
            (
                "empty option",
                {
                    **self.question,
                    "options": {
                        "A": "3", "B": "4", "C": "5", "D": ""
                    }
                }
            ),
            (
                "non-string option",
                {
                    **self.question,
                    "options": {
                        "A": "3", "B": "4", "C": "5", "D": 7
                    }
                }
            ),
            ("invalid answer", {**self.question, "correct_answer": "E"}),
            ("invalid category", {**self.question, "category": "History"}),
            ("invalid difficulty", {**self.question, "difficulty": "Extreme"})
        ]

        for description, value in cases:
            with self.subTest(partition=description):
                with self.assertRaises(ValueError):
                    validate_question(value)

    def test_add_valid_duplicate_and_invalid_partitions(self):
        # Valid new ID, duplicate ID and invalid question partitions.
        self.assertEqual(
            add_question(self.question, str(self.path)),
            self.question
        )

        self.assertEqual(
            load_questions(str(self.path)),
            [self.question]
        )

        with self.assertRaises(ValueError):
            add_question(self.question, str(self.path))

        invalid = {
            **self.question,
            "correct_answer": "E",
            "id": "Q002"
        }

        with self.assertRaises(ValueError):
            add_question(invalid, str(self.path))

        self.assertEqual(
            load_questions(str(self.path)),
            [self.question]
        )

    def test_load_valid_empty_wrong_shape_and_invalid_record(self):
        # Partitions: empty list, valid list, wrong structure, invalid record.
        self.assertEqual(
            load_questions(str(self.path)),
            []
        )

        self.write_bank([self.question])

        self.assertEqual(
            load_questions(str(self.path)),
            [self.question]
        )

        self.write_bank({"questions": [self.question]})

        with self.assertRaises(ValueError):
            load_questions(str(self.path))

        self.write_bank([
            {**self.question, "difficulty": "Extreme"}
        ])

        with self.assertRaises(ValueError):
            load_questions(str(self.path))

    def test_filter_valid_and_invalid_partitions(self):
        science = {
            **self.question,
            "id": "Q002",
            "category": "Science",
            "difficulty": "Hard"
        }

        bank = [self.question, science]

        # Valid partitions with no filters, one filter and both filters.
        self.assertEqual(filter_questions(bank), bank)

        self.assertEqual(
            filter_questions(bank, category="Maths"),
            [self.question]
        )

        self.assertEqual(
            filter_questions(bank, difficulty="Hard"),
            [science]
        )

        self.assertEqual(
            filter_questions(
                bank,
                category="Science",
                difficulty="Hard"
            ),
            [science]
        )

        self.assertEqual(
            filter_questions(
                bank,
                category="Maths",
                difficulty="Hard"
            ),
            []
        )

        self.assertEqual(
            filter_questions([], category="Maths"),
            []
        )

        # Invalid category and difficulty partitions.
        for kwargs in (
            {"category": "History"},
            {"difficulty": "Extreme"}
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    filter_questions(bank, **kwargs)

        with self.assertRaises(ValueError):
            filter_questions("not a list")

    def test_edit_valid_invalid_and_missing_partitions(self):
        self.write_bank([self.question])

        update = {
            **self.question,
            "text": "What is two plus two?"
        }

        self.assertEqual(
            edit_question("Q001", update, str(self.path)),
            update
        )

        with self.assertRaises(ValueError):
            edit_question(
                "Q001",
                {**update, "text": ""},
                str(self.path)
            )

        with self.assertRaises(ValueError):
            edit_question(
                "Q001",
                {**update, "id": "Q002"},
                str(self.path)
            )

        with self.assertRaises(ValueError):
            edit_question(
                "Q999",
                {**update, "id": "Q999"},
                str(self.path)
            )

        self.assertEqual(
            load_questions(str(self.path)),
            [update]
        )

    def test_delete_found_and_not_found_partitions(self):
        # Invalid partition: question does not exist.
        with self.assertRaises(ValueError):
            delete_question("Q999", str(self.path))

        # Valid partition: question exists.
        self.write_bank([self.question])

        self.assertEqual(
            delete_question("Q001", str(self.path)),
            self.question
        )

        self.assertEqual(
            load_questions(str(self.path)),
            []
        )

    def test_stats_valid_empty_and_invalid_partitions(self):
        # Empty question bank.
        self.assertEqual(
            get_question_stats([])["total"],
            0
        )

        # Valid question bank.
        second = {
            **self.question,
            "id": "Q002",
            "category": "Science",
            "difficulty": "Hard"
        }

        stats = get_question_stats([self.question, second])

        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["by_category"]["Maths"], 1)
        self.assertEqual(stats["by_category"]["Science"], 1)
        self.assertEqual(stats["by_difficulty"]["Hard"], 1)

        # Invalid input partitions.
        with self.assertRaises(ValueError):
            get_question_stats("not a list")

        with self.assertRaises(ValueError):
            get_question_stats([
                {**self.question, "category": "History"}
            ])
