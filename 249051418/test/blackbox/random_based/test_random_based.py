
import random
import unittest

from question_manager import validate_question


class TestRandomBased(unittest.TestCase):

    def setUp(self):
        self.rng = random.Random(3095)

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

    def test_random_valid_questions(self):
        for number in range(30):
            a = self.rng.randint(1, 100)
            b = self.rng.randint(1, 100)
            answer = a + b

            question = {
                **self.question,
                "id": f"R{number:03}",
                "text": f"What is {a} + {b}?",
                "options": {
                    "A": str(answer - 1),
                    "B": str(answer),
                    "C": str(answer + 1),
                    "D": str(answer + 2)
                },
                "difficulty": self.rng.choice(
                    ["Easy", "Medium", "Hard"]
                )
            }

            with self.subTest(number=number):
                self.assertTrue(validate_question(question))

    def test_random_invalid_questions(self):
        invalid_fields = [
            "id", "text", "correct_answer",
            "category", "difficulty", "options"
        ]

        for number in range(30):
            field = self.rng.choice(invalid_fields)
            question = {**self.question}

            if field in ["id", "text"]:
                question[field] = " " * self.rng.randint(1, 5)

            elif field == "correct_answer":
                question[field] = self.rng.choice("EFGH")

            elif field == "category":
                question[field] = f"Invalid{self.rng.randint(1, 999)}"

            elif field == "difficulty":
                question[field] = f"Level{self.rng.randint(1, 999)}"

            else:
                question["options"] = {
                    "A": "3", "B": "4", "C": "5"
                }

            with self.subTest(number=number, field=field):
                with self.assertRaises(ValueError):
                    validate_question(question)
