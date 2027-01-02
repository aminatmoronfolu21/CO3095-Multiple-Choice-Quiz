
# Symbolic Execution and Concolic Testing

## Function 1: validate_question()

### Purpose

The function checks whether a multiple-choice question has
the required fields and valid values before allowing it
to be saved.

### Symbolic Conditions

D = Question is a dictionary
F = All six required fields are present
I = Question ID is a non-empty string
T = Question text is a non-empty string
O = Options are a dictionary containing A, B, C and D
V = All four options contain non-empty strings
A = Correct answer is one of A, B, C or D
C = Category is valid
H = Difficulty is valid

### Symbolic Execution Tree

Start: validate_question(question)
|
+-- D false --> ValueError
|
+-- D true
    |
    +-- F false --> ValueError
    |
    +-- F true
        |
        +-- I false --> ValueError
        |
        +-- I true
            |
            +-- T false --> ValueError
            |
            +-- T true
                |
                +-- O false --> ValueError
                |
                +-- O true
                    |
                    +-- V false --> ValueError
                    |
                    +-- V true
                        |
                        +-- A false --> ValueError
                        |
                        +-- A true
                            |
                            +-- C false --> ValueError
                            |
                            +-- C true
                                |
                                +-- H false --> ValueError
                                |
                                +-- H true --> Return True

### Symbolic Path Conditions

| Path | Condition | Expected outcome |
|---|---|---|
| P1 | NOT D | ValueError |
| P2 | D AND NOT F | ValueError |
| P3 | D AND F AND NOT I | ValueError |
| P4 | D AND F AND I AND NOT T | ValueError |
| P5 | D AND F AND I AND T AND NOT O | ValueError |
| P6 | D AND F AND I AND T AND O AND NOT V | ValueError |
| P7 | D AND F AND I AND T AND O AND V AND NOT A | ValueError |
| P8 | D AND F AND I AND T AND O AND V AND A AND NOT C | ValueError |
| P9 | D AND F AND I AND T AND O AND V AND A AND C AND NOT H | ValueError |
| P10 | D AND F AND I AND T AND O AND V AND A AND C AND H | True |

These are simplified path conditions. The required-field
loop and individual answer-option checks also contain
internal decisions.

## Concolic Testing Example

Concolic testing combines concrete execution with
symbolic reasoning about the conditions encountered.

### Execution 1: Valid Input

Concrete input:
A complete question dictionary containing valid values.

Path condition:
D AND F AND I AND T AND O AND V AND A AND C AND H

Expected result:
True

### Execution 2: Negate the Text Condition

Starting from the valid input, change:

"text": "What is 2 + 2?"

to:

"text": ""

The text-validation condition now becomes false.

Path condition:
D AND F AND I AND NOT T

Expected result:
ValueError

### Execution 3: Negate the Category Condition

Restore the valid text and change:

"category": "Maths"

to:

"category": "History"

Path condition:
D AND F AND I AND T AND O AND V AND A AND NOT C

Expected result:
ValueError

### Interpretation

Each modified input targets a different decision path.
The expected paths must be checked against actual test
executions and their results recorded.

This is a manually guided concolic-style analysis, not
an automated symbolic constraint solver.

## Concolic Test Execution Results

Testing tool: Python unittest

Function tested: validate_question()

| Test case | Input | Expected result | Actual result | Status |
|---|---|---|---|---|
| C01 | Valid question dictionary | Returns True | Returned True | PASS |
| C02 | Empty question text | Raises ValueError | Raised ValueError | PASS |
| C03 | Invalid category "History" | Raises ValueError | Raised ValueError | PASS |

### Test Execution Summary

- Concolic-style test methods executed: 3
- Concolic-style test methods passed: 3
- Concolic-style test methods failed: 0
- Total project test methods executed: 29
- Total project test methods passed: 29

These tests use manually selected concrete inputs guided by
symbolic path conditions. They demonstrate a concolic-style
testing approach rather than automated constraint solving.

---

## Function 2: filter_questions()

### Purpose

The questions are filtered by category, difficulty, or both.

### Symbolic Conditions

L = Input is a list
C = Category is valid or not supplied
D = Difficulty is valid or not supplied
M = Question matches the category or no category is supplied
H = Question matches the difficulty or no difficulty is supplied

### Simplified Symbolic Paths

| Path | Condition | Expected result |
|---|---|---|
| P1 | NOT L | ValueError |
| P2 | L AND NOT C | ValueError |
| P3 | L AND C AND NOT D | ValueError |
| P4 | L AND C AND D AND NOT M | Skip question |
| P5 | L AND C AND D AND M AND NOT H | Skip question |
| P6 | L AND C AND D AND M AND H | Include question |

These paths summarise the main decisions. The loop and
short-circuit evaluations have additional execution paths.

### Concolic-Style Test Scenarios

Starting question bank:
Q001 = Maths, Easy
Q002 = Science, Medium

| Test | Category | Difficulty | Expected result |
|---|---|---|---|
| F01 | None | None | Q001, Q002 |
| F02 | Maths | None | Q001 |
| F03 | Maths | Hard | Empty list |
| F04 | History | None | ValueError |

### Path Exploration

F01 begins with no active filters.

F02 activates the category condition, which causes
the Science question to be skipped.

F03 activates both filters, so neither question matches.

F04 uses an invalid category, which triggers ValueError.

These cases are manually selected using symbolic reasoning
about the program conditions. They are not generated by
an automated concolic solver.
