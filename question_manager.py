
import json


def validate_question(question):
    if not isinstance(question, dict):
        raise ValueError("Question must be a dictionary.")

    required_fields = [
        "id", "text", "options", "correct_answer",
        "category", "difficulty"
    ]

    for field in required_fields:
        if field not in question:
            raise ValueError(f"Missing required field: {field}")

    if not isinstance(question["id"], str) or not question["id"].strip():
        raise ValueError("Question ID cannot be empty.")

    if not isinstance(question["text"], str) or not question["text"].strip():
        raise ValueError("Question text cannot be empty.")

    options = question["options"]

    if not isinstance(options, dict) or set(options.keys()) != {"A", "B", "C", "D"}:
        raise ValueError("A question must have options A, B, C and D.")

    if any(not isinstance(answer, str) or not answer.strip() for answer in options.values()):
        raise ValueError("All four answer options must contain text.")

    if question["correct_answer"] not in options:
        raise ValueError("Correct answer must be A, B, C or D.")

    if question["category"] not in ["Maths", "Science", "General Knowledge"]:
        raise ValueError("Invalid question category.")

    if question["difficulty"] not in ["Easy", "Medium", "Hard"]:
        raise ValueError("Invalid difficulty level.")

    return True



def load_questions(path="questions.json"):
    try:
        with open(path, "r", encoding="utf-8") as file:
            questions = json.load(file)

    except FileNotFoundError:
        # A missing question bank is treated as an empty bank.
        return []

    except json.JSONDecodeError as error:
        # Reject corrupted or incorrectly formatted JSON.
        raise ValueError(
            "Invalid JSON format in question bank."
        ) from error

    if not isinstance(questions, list):
        raise ValueError("Question bank must contain a list.")

    for question in questions:
        validate_question(question)

    return questions



def filter_questions(questions, category=None, difficulty=None):
    categories = ["Maths", "Science", "General Knowledge"]
    difficulties = ["Easy", "Medium", "Hard"]

    if not isinstance(questions, list):
        raise ValueError("Questions must be a list.")

    if category is not None and category not in categories:
        raise ValueError("Invalid category filter.")

    if difficulty is not None and difficulty not in difficulties:
        raise ValueError("Invalid difficulty filter.")

    filtered = []

    for question in questions:
        if category is not None and question["category"] != category:
            continue

        if difficulty is not None and question["difficulty"] != difficulty:
            continue

        filtered.append(question)

    return filtered






def add_question(question, file_path="questions.json"):
    validate_question(question)

    with open(file_path, "r", encoding="utf-8") as file:
        questions_bank = json.load(file)

    for existing_question in questions_bank:
        if existing_question["id"] == question["id"]:
            raise ValueError("A question with this ID already exists.")

    questions_bank.append(question)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(questions_bank, file, indent=4)

    return question


def edit_question(question_id, updated_question, file_path="questions.json"):
    validate_question(updated_question)

    if updated_question["id"] != question_id:
        raise ValueError("Question ID cannot be changed.")

    questions = load_questions(file_path)

    for index, question in enumerate(questions):
        if question["id"] == question_id:
            questions[index] = updated_question

            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(questions, file, indent=4)

            return updated_question

    raise ValueError("Question ID not found.")



def delete_question(
    question_id,
    file_path="questions.json",
    require_confirmation=False
):
    questions = load_questions(file_path)

    for index, question in enumerate(questions):
        if question["id"] == question_id:

            if require_confirmation:
                # Display the question before asking for confirmation.
                print("Question selected for deletion:")
                print(f"ID: {question['id']}")
                print(f"Question: {question['text']}")

                answer = input(
                    "Are you sure you want to delete this question? "
                    "(yes/no): "
                ).strip().lower()

                if answer not in ("yes", "y"):
                    print("Deletion cancelled.")
                    return None

            removed_question = questions.pop(index)

            with open(file_path, "w", encoding="utf-8") as file:
                json.dump(questions, file, indent=4)

            return removed_question

    raise ValueError("Question ID not found.")


def get_question_stats(questions):
    if not isinstance(questions, list):
        raise ValueError("Questions must be a list.")

    stats = {
        "total": len(questions),
        "by_category": {
            "Maths": 0,
            "Science": 0,
            "General Knowledge": 0
        },
        "by_difficulty": {
            "Easy": 0,
            "Medium": 0,
            "Hard": 0
        }
    }

    for question in questions:
        validate_question(question)

        category = question["category"]
        difficulty = question["difficulty"]

        stats["by_category"][category] += 1
        stats["by_difficulty"][difficulty] += 1

    return stats


