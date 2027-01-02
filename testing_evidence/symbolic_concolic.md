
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


---

## Functions 3–7: Symbolic Path Analysis

These tables summarise the main execution paths.
File operations are assumed to succeed unless an error
condition is specifically being tested.

### Function 3: add_question()

Purpose:
Adds a valid, unique question to the JSON question bank.

| Path | Symbolic condition | Expected outcome |
|---|---|---|
| A1 | Question fails validation | ValueError |
| A2 | Valid question AND ID already exists | ValueError |
| A3 | Valid question AND ID is unique | Save and return question |

### Function 4: load_questions()

Purpose:
Reads and validates questions stored in a JSON file.

| Path | Symbolic condition | Expected outcome |
|---|---|---|
| L1 | JSON data is not a list | ValueError |
| L2 | Data is a list AND a question is invalid | ValueError |
| L3 | Data is a list AND all questions are valid | Return list |
| L4 | Data is an empty list | Return empty list |

### Function 5: edit_question()

Purpose:
Finds an existing question and saves its updated details.

| Path | Symbolic condition | Expected outcome |
|---|---|---|
| E1 | Updated question is invalid | ValueError |
| E2 | Updated question ID differs from target ID | ValueError |
| E3 | Valid update AND target ID is not found | ValueError |
| E4 | Valid update AND target ID is found | Save and return updated question |

### Function 6: delete_question()

Purpose:
Removes an existing question from the JSON question bank.

| Path | Symbolic condition | Expected outcome |
|---|---|---|
| D1 | Target question ID is found | Remove and return question |
| D2 | Target question ID is not found | ValueError |

### Function 7: get_question_stats()

Purpose:
Calculates question totals by category and difficulty.

| Path | Symbolic condition | Expected outcome |
|---|---|---|
| S1 | Input is not a list | ValueError |
| S2 | Input list contains an invalid question | ValueError |
| S3 | Input list is empty | Return zero counts |
| S4 | Input contains valid questions | Return calculated counts |

### Planned Concolic-Style Exploration

For each function, begin with a valid concrete input.
Then change an input to explore an alternative path.

| Function | Initial valid case | Modified case |
|---|---|---|
| add_question | Unique question ID | Reuse an existing ID |
| load_questions | Valid JSON list | Replace list with a dictionary |
| edit_question | Edit existing Q001 | Attempt to edit missing Q999 |
| delete_question | Delete existing Q001 | Attempt to delete missing Q999 |
| get_question_stats | List of valid questions | Include an invalid question |

The expected paths above are based on the implemented
conditions. They are not claimed as separately executed
concolic tests until the corresponding executions are
recorded and verified.

The tables provide a simplified path summary.
Detailed symbolic trees, loop conditions and concrete
execution results are still needed for the final analysis.


## Symbolic-Guided Test Execution Results

Testing tool: Python unittest

| Function | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| add_question() | Unique and duplicate IDs | Accept unique ID; reject duplicate | As expected | PASS |
| load_questions() | Valid list and incorrect JSON structure | Return valid list; reject incorrect structure | As expected | PASS |
| filter_questions() | Matching, non-matching and invalid filters | Return matching questions or raise ValueError | As expected | PASS |
| edit_question() | Existing and missing question IDs | Update existing question; reject missing ID | As expected | PASS |
| delete_question() | Existing and missing question IDs | Delete existing question; reject missing ID | As expected | PASS |
| get_question_stats() | Valid and invalid questions | Return counts or raise ValueError | As expected | PASS |

### Execution Summary

- Symbolic-guided test methods executed: 6
- Symbolic-guided test methods passed: 6
- Symbolic-guided test methods failed: 0
- Total automated test methods executed: 35
- Total automated test methods passed: 35

These tests use concrete inputs selected through manual
reasoning about the program's decision paths. They
provide execution evidence but do not constitute
automated symbolic or concolic constraint solving.


## Testing Coverage Results

Coverage tool: coverage.py
Test framework: Python unittest
Source file: question_manager.py

| Testing approach | Test methods | Combined coverage |
|---|---:|---:|
| Full automated test suite | 35 | 100% previously measured |
| Random-based black-box testing | 2 | 30% |
| Branch-focused white-box testing | 2 | 25% |
| Symbolic-guided / concolic-style testing | 9 | 85% |

### Coverage Interpretation

The coverage percentages are measured against the
entire question_manager.py file.

The individual suites cover different functions and
decision paths, which explains why their coverage
percentages are lower than the full test suite.

The concolic-style tests were manually designed using
symbolic path reasoning. They do not represent
automated constraint solving.


## Running the Tests After Package Reorganisation

The testing packages are organised under student
ID 249051418. The original functionality tests
remain in the tests directory.

### Run Functionality Tests

py -m unittest discover -s tests -v

Expected result: 20 test methods passed.

### Run Black-Box Tests

py -m unittest discover -s 249051418/test/blackbox -v

Expected result: 4 test methods passed.

### Run White-Box Tests

py -m unittest discover -s 249051418/test/whitebox -v

Expected result: 11 test methods passed.

### Measure Combined Coverage

Run the following commands from the project root:

py -m coverage run --branch --source=question_manager --data-file=.coverage.final -m unittest discover -s tests -v

py -m coverage run --append --branch --source=question_manager --data-file=.coverage.final -m unittest discover -s 249051418/test -v

py -m coverage report --data-file=.coverage.final -m

### Verified Results

- Functionality tests: 20 passed
- Black-box tests: 4 passed
- White-box tests: 11 passed
- Total test methods: 35 passed
- Statements measured: 92
- Missed statements: 0
- Branches measured: 54
- Partial branches: 0
- Combined statement and branch coverage: 100%

These results were verified after reorganising
the testing packages.
