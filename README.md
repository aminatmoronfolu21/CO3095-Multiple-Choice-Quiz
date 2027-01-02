# CO3095 Multiple Choice Quiz — Question Management

CO3095 Software Measurement and Quality Assurance group assignment, academic year 2026–27.

This repository contains the Python question-management component developed as Person 1's contribution to a group multiple-choice quiz application. Other quiz components are the responsibility of the wider group; this README documents the functionality and tests currently verified for Question Management.

## Requirements

- Python 3 (the tests were executed locally with Python 3.14.3).
- PyCharm, or another environment capable of running Python from the project root.
- `coverage.py` for coverage measurement. The application itself uses Python's standard library for JSON storage.

To install the optional coverage tool:

```powershell
py -m pip install coverage
```

On systems without the Windows `py` launcher, substitute `python` for `py` in the commands below.

## Project layout

```text
question_manager.py                         # Question Management functions
questions.json                              # Example persistent question bank
tests/                                      # 20 functionality test methods
249051418/test/blackbox/equivalence_partitioning/ # 10 test methods
249051418/test/blackbox/random_based/       # 6 test methods
249051418/test/whitebox/branch_coverage/    # 9 test methods
249051418/test/whitebox/concolic/           # 15 test methods
testing_evidence/                            # Symbolic and testing notes
```

## Implemented Question Management functions

- `validate_question(question)`: validates fields, types, answer choices, category and difficulty.
- `add_question(question, file_path="questions.json")`: saves a valid question if its ID is unique.
- `load_questions(path="questions.json")`: reads and validates a JSON list of questions.
- `filter_questions(questions, category=None, difficulty=None)`: filters by category, difficulty or both.
- `edit_question(question_id, updated_question, file_path="questions.json")`: updates an existing question without changing its ID.
- `delete_question(question_id, file_path="questions.json")`: removes a matching question by ID.
- `get_question_stats(questions)`: returns total counts and category/difficulty counts.

Permitted categories: `Maths`, `Science`, `General Knowledge`. Permitted difficulties: `Easy`, `Medium`, `Hard`. Each question has four options named `A`, `B`, `C` and `D`.

`question_manager.py` provides functions rather than an interactive command-line menu. To inspect the example bank from the project root, run:

```powershell
py -c "from question_manager import load_questions; print(load_questions())"
```

Tests use temporary files so they do not overwrite the example `questions.json`.

## Run the tests

Open the repository as a project in PyCharm, select a Python interpreter, and open the Terminal **at the repository root**.

```powershell
# Functionality tests — 20
py -m unittest discover -s tests -v

# Equivalence partitioning — 10
py -m unittest discover -s 249051418/test/blackbox/equivalence_partitioning -v

# Random-based black-box testing — 6
py -m unittest discover -s 249051418/test/blackbox/random_based -v

# Branch-focused white-box testing — 9
py -m unittest discover -s 249051418/test/whitebox/branch_coverage -v

# Symbolic-guided / concolic-style tests — 15
py -m unittest discover -s 249051418/test/whitebox/concolic -v
```

Run all technique-specific tests together with:

```powershell
py -m unittest discover -s 249051418/test -v
```

The functionality suite and technique suites live in **different locations**; run both discovery commands to execute all 60 methods.

## Combined coverage measurement

```powershell
py -m coverage run --branch --source=question_manager --data-file=.coverage.final -m unittest discover -s tests -v
py -m coverage run --append --branch --source=question_manager --data-file=.coverage.final -m unittest discover -s 249051418/test -v
py -m coverage report --data-file=.coverage.final -m
```

Measured locally on 2 January 2027: **60 tests passed** (20 functionality and 40 technique-specific). For `question_manager.py`: 92 measured statements, 0 missed statements, 54 branches, 0 partial branches, **100% combined statement/branch coverage**.

## Individual technique coverage

Each percentage below is coverage.py's combined statement-and-branch coverage for the entire `question_manager.py` file, measured using only that particular suite.

| Technique | Methods passed | Combined coverage |
|---|---:|---:|
| Equivalence partitioning | 10 | 99% |
| Random-based testing | 6 | 95% |
| Branch-focused white-box testing | 9 | 99% |
| Symbolic-guided / concolic-style testing | 15 | 93% |

The unweighted mean of the four percentages is 96.5%. It is a coverage summary, **not** an assessment grade and **not** a separate measurement of branch coverage alone.

For an individual technique, repeat the relevant command using the `coverage run --branch --source=question_manager` prefix and its own `--data-file` value, then `coverage report` with the same value.

## Symbolic execution and concolic-style evidence

See `testing_evidence/symbolic_concolic.md` for simplified symbolic trees, path conditions, test input choices and execution results. Inputs were **manually selected by symbolic reasoning**; an automated concolic constraint solver was not used. Complete branch coverage does not prove every possible execution path was tested.

## Limitations and group integration

The tests and coverage numbers above apply to the **Question Management** component on its feature branch, not to a completed, integrated application. The final group deliverable must be validated again after integration into `main`, including any other members' functionality and tests.
