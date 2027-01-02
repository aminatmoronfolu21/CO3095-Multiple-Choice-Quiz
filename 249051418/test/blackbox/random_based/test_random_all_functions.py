
"""Reproducible random-based tests for Question Management."""

import json
import random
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


CATEGORIES = ("Maths", "Science", "General Knowledge")
DIFFICULTIES = ("Easy", "Medium", "Hard")


class TestRandomAllFunctions(unittest.TestCase):

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)

        self.file_path = Path(temporary.name) / "questions.json"

        # Fixed seed allows the random tests to be reproduced.
        self.rng = random.Random(3095)

        self.save([])

    def save(self, bank):
        self.file_path.write_text(
            json.dumps(bank),
            encoding="utf-8"
        )

    def make_question(self, i):
        return {
            "id": f"R{i:04d}",
            "text": f"Random question {i}?",
            "options": {
                "A": "one",
                "B": "two",
                "C": "three",
                "D": "four"
            },
            "correct_answer": self.rng.choice("ABCD"),
            "category": self.rng.choice(CATEGORIES),
            "difficulty": self.rng.choice(DIFFICULTIES)
        }

    def test_random_valid_add_load_filter_and_stats(self):
        # Generate 45 valid questions using random permitted values.
        questions = [
            self.make_question(i)
            for i in range(45)
        ]

        for question in questions:
            with self.subTest(identifier=question["id"]):
                self.assertTrue(validate_question(question))

                self.assertEqual(
                    add_question(question, str(self.file_path)),
                    question
                )

        loaded = load_questions(str(self.file_path))

        self.assertEqual(loaded, questions)

        self.assertEqual(
            get_question_stats(loaded)["total"],
            len(loaded)
        )

        # Check 30 randomly selected combinations of filters.
        for _ in range(30):
            cat = self.rng.choice((None,) + CATEGORIES)
            diff = self.rng.choice((None,) + DIFFICULTIES)

            expected = [
                q for q in loaded
                if (cat is None or q["category"] == cat)
                and (diff is None or q["difficulty"] == diff)
            ]

            self.assertEqual(
                filter_questions(
                    loaded,
                    category=cat,
                    difficulty=diff
                ),
                expected
            )

    def test_random_invalid_validation_mutations(self):
        # Randomly apply one invalid change to a valid question.
        mutations = (
            lambda q: {**q, "id": ""},
            lambda q: {**q, "text": ""},
            lambda q: {
                **q,
                "options": {
                    "A": "one",
                    "B": "two",
                    "C": "three"
                }
            },
            lambda q: {
                **q,
                "options": {
                    "A": "one",
                    "B": "two",
                    "C": "three",
                    "D": ""
                }
            },
            lambda q: {**q, "correct_answer": "E"},
            lambda q: {**q, "category": "History"},
            lambda q: {**q, "difficulty": "Extreme"}
        )

        for i in range(70):
            question = self.make_question(i)

            mutation = mutations[
                self.rng.randrange(len(mutations))
            ]

            invalid_question = mutation(question)

            with self.subTest(iteration=i):
                with self.assertRaises(ValueError):
                    validate_question(invalid_question)

                with self.assertRaises(ValueError):
                    add_question(
                        invalid_question,
                        str(self.file_path)
                    )

    def test_random_crud_update_delete_missing(self):
        # Randomly update valid questions and test missing IDs.
        for i in range(25):
            self.save([])

            question = self.make_question(i)

            self.assertEqual(
                add_question(question, str(self.file_path)),
                question
            )

            with self.assertRaises(ValueError):
                add_question(question, str(self.file_path))

            altered = {
                **question,
                "text": (
                    f"Updated random question "
                    f"{self.rng.randint(100, 999)}?"
                )
            }

            self.assertEqual(
                edit_question(
                    question["id"],
                    altered,
                    str(self.file_path)
                ),
                altered
            )

            with self.assertRaises(ValueError):
                edit_question(
                    "MISSING",
                    {**altered, "id": "MISSING"},
                    str(self.file_path)
                )

            self.assertEqual(
                delete_question(
                    question["id"],
                    str(self.file_path)
                ),
                altered
            )

            self.assertEqual(
                load_questions(str(self.file_path)),
                []
            )

            with self.assertRaises(ValueError):
                delete_question(
                    question["id"],
                    str(self.file_path)
                )

    def test_random_invalid_filter_and_saved_data(self):
        questions = [
            self.make_question(i)
            for i in range(15)
        ]

        # Randomly select invalid filter values.
        for _ in range(20):
            if self.rng.choice((True, False)):
                with self.assertRaises(ValueError):
                    filter_questions(
                        questions,
                        category=self.rng.choice(
                            ("History", "Sports")
                        )
                    )
            else:
                with self.assertRaises(ValueError):
                    filter_questions(
                        questions,
                        difficulty=self.rng.choice(
                            ("Extreme", "Impossible")
                        )
                    )

        with self.assertRaises(ValueError):
            filter_questions("not a list")

        # Store randomly invalid question data.
        for i in range(15):
            question = self.make_question(i)

            field = self.rng.choice(
                ("category", "difficulty")
            )

            question[field] = "NotAllowed"
            self.save([question])

            with self.assertRaises(ValueError):
                load_questions(str(self.file_path))

        # Invalid JSON structure.
        self.save({"questions": questions})

        with self.assertRaises(ValueError):
            load_questions(str(self.file_path))

        # Invalid and empty statistics inputs.
        with self.assertRaises(ValueError):
            get_question_stats("not a list")

        with self.assertRaises(ValueError):
            get_question_stats([
                {
                    **questions[0],
                    "category": "NotAllowed"
                }
            ])

        self.assertEqual(
            get_question_stats([])["total"],
            0
        )
