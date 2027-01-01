
import json


def add_question(question, file_path="questions.json"):
    with open(file_path, "r", encoding="utf-8") as file:
        questions_bank = json.load(file)


    questions_bank.append(question)


    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(questions_bank, file, indent=4)

    return question
