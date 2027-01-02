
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


---

# Additional Symbolic Execution Trees

The following trees model the main decisions in the
remaining functions. Repeated loop iterations are
summarised rather than expanded individually.

## Function 2: filter_questions() - Execution Tree

Symbols:
L = Input is a list
C = Category filter is valid
D = Difficulty filter is valid
M = Current question matches category
H = Current question matches difficulty

Start
|
+-- L false --> ValueError
|
+-- L true
    |
    +-- C false --> ValueError
    |
    +-- C true
        |
        +-- D false --> ValueError
        |
        +-- D true
            |
            +-- For each question
                |
                +-- M false --> Skip question
                |
                +-- M true
                    |
                    +-- H false --> Skip question
                    |
                    +-- H true --> Include question
            |
            +-- Return filtered list

When a filter is not supplied, its matching condition
is treated as true. The loop repeats until all
questions have been examined.

## Function 3: add_question() - Execution Tree

Symbols:
V = Question passes validation
U = Question ID is unique

Start
|
+-- Validate question
    |
    +-- V false --> ValueError
    |
    +-- V true
        |
        +-- Load existing questions
            |
            +-- U false --> ValueError
            |
            +-- U true
                |
                +-- Append question
                |
                +-- Save JSON file
                |
                +-- Return added question

Main path conditions:

A1 = NOT V
A2 = V AND NOT U
A3 = V AND U

Example values:

A2: ID Q001 already exists.
A3: ID Q002 does not already exist.

## Function 4: load_questions() - Execution Tree

Symbols:
L = Loaded JSON data is a list
V = Current question passes validation

Start
|
+-- Read JSON data
    |
    +-- L false --> ValueError
    |
    +-- L true
        |
        +-- For each question
            |
            +-- V false --> ValueError
            |
            +-- V true --> Continue checking
        |
        +-- Return validated list

Main path conditions:

L1 = NOT L
L2 = L AND at least one NOT V
L3 = L AND every question satisfies V

An empty list follows L3 because there are no invalid
questions to reject.

Example values:

L1: JSON contains a dictionary instead of a list.
L3: JSON contains a list of valid questions.

## Function 5: edit_question() - Execution Tree

Symbols:
V = Updated question passes validation
I = Updated question ID matches the target ID
F = Target question ID is found

Start
|
+-- V false --> ValueError
|
+-- V true
    |
    +-- I false --> ValueError
    |
    +-- I true
        |
        +-- Load question bank
        |
        +-- Search for target ID
            |
            +-- F false --> ValueError
            |
            +-- F true
                |
                +-- Replace question
                |
                +-- Save updated JSON
                |
                +-- Return updated question

Main path conditions:

E1 = NOT V
E2 = V AND NOT I
E3 = V AND I AND NOT F
E4 = V AND I AND F

Example values:

E3: Attempt to edit Q999 when it does not exist.
E4: Update the text of an existing Q001.

## Function 6: delete_question() - Execution Tree

Symbol:
F = Target question ID is found

Start
|
+-- Load question bank
|
+-- Search for target ID
    |
    +-- F false --> ValueError
    |
    +-- F true
        |
        +-- Remove question
        |
        +-- Save updated JSON
        |
        +-- Return deleted question

Main path conditions:

D1 = F
D2 = NOT F

Example values:

D1: Delete an existing Q001.
D2: Attempt to delete missing Q999.

## Function 7: get_question_stats() - Execution Tree

Symbols:
L = Input is a list
V = Current question passes validation

Start
|
+-- L false --> ValueError
|
+-- L true
    |
    +-- Initialise counters
    |
    +-- For each question
        |
        +-- V false --> ValueError
        |
        +-- V true
            |
            +-- Increase total count
            |
            +-- Increase category count
            |
            +-- Increase difficulty count
    |
    +-- Return statistics dictionary

Main path conditions:

S1 = NOT L
S2 = L AND at least one NOT V
S3 = L AND empty list
S4 = L AND non-empty list AND all V

Example values:

S3: No questions produces zero counts.
S4: One valid Maths question increases the
total and Maths counters to one.

## Limitations of the Simplified Trees

These trees represent the main validation, search
and filtering decisions.

Additional paths may arise from individual validation
conditions, loop iterations, file operations and
short-circuit evaluation. The exact conditions must
be checked against the implementation.

The symbolic-guided tests use manually selected
concrete values. No automated constraint solver
was used.


---

# Symbolic Path-to-Test Evidence

The following table connects the symbolic path conditions
to the concrete inputs used in the symbolic-guided tests.

Testing framework: Python unittest

## Executed Symbolic Paths

| Function | Path | Concrete test input | Actual outcome | Status |
|---|---|---|---|---|
| validate_question() | P10 | Complete valid question | Returned True | PASS |
| validate_question() | P4 | Question text changed to an empty string | Raised ValueError | PASS |
| validate_question() | P8 | Category changed to History | Raised ValueError | PASS |
| filter_questions() | P6 | Q001 matches Maths category | Q001 included | PASS |
| filter_questions() | P4 | Science question with Maths filter | Question skipped | PASS |
| filter_questions() | P5 | Maths question with Hard difficulty filter | Question skipped | PASS |
| filter_questions() | P2 | Category set to History | Raised ValueError | PASS |
| add_question() | A3 | Add Q001 to an empty question bank | Question added | PASS |
| add_question() | A2 | Add Q001 again | Raised ValueError | PASS |
| load_questions() | L3 | JSON list containing valid Q001 | Returned question list | PASS |
| load_questions() | L1 | JSON dictionary instead of list | Raised ValueError | PASS |
| edit_question() | E4 | Update existing Q001 | Updated question returned | PASS |
| edit_question() | E3 | Edit missing Q999 | Raised ValueError | PASS |
| delete_question() | D1 | Delete existing Q001 | Question removed | PASS |
| delete_question() | D2 | Delete missing Q999 | Raised ValueError | PASS |
| get_question_stats() | S4 | One valid Maths question | Correct counts returned | PASS |
| get_question_stats() | S2 | Question with difficulty Extreme | Raised ValueError | PASS |

## Test Methods Used

The execution evidence comes from:

- test_concolic.py
- test_symbolic_guided_paths.py

These files are located in:

249051418/test/whitebox/concolic/

The nine test methods in this package passed when
executed using Python unittest.

## Interpretation

The tests demonstrate how different concrete inputs
follow different symbolic paths through the functions.

For example, add_question() accepts a question with a
unique ID but rejects the same question when that ID
already exists.

Likewise, edit_question() successfully updates an
existing question but raises ValueError when the
requested question cannot be found.

Multiple symbolic paths can be exercised within one
test method, so the number of table rows is greater
than the number of test methods.

## Limitations and Remaining Paths

Not every symbolic path is individually demonstrated
by the concolic-style test package.

Examples of paths requiring further individual
verification include:

- Invalid input types and other validation failures
  in validate_question().
- Invalid difficulty and non-list input in
  filter_questions().
- Invalid questions passed to add_question().
- Invalid saved questions and empty lists in
  load_questions().
- Invalid updates and mismatched IDs in
  edit_question().
- Non-list input and empty banks in
  get_question_stats().

Some of these conditions are tested elsewhere in the
functionality test suite, but this does not make them
separate concolic-style executions.

The symbolic-guided tests were manually designed.
They do not use an automated constraint solver.

The full combined test suite separately achieved 100%
coverage of question_manager.py. This is a coverage
measurement rather than proof that every possible
execution path has been tested.


---

## Updated Symbolic-Guided Testing Results

Following additional symbolic path testing, six new
test methods were added to the concolic-style package.

Testing tool: Python unittest

Test file:
249051418/test/whitebox/concolic/test_remaining_symbolic_paths.py

### Additional Symbolic Paths Tested

| Function | Symbolic path | Concrete input | Actual result | Status |
|---|---|---|---|---|
| validate_question() | P1 | Input is a list instead of a dictionary | ValueError | PASS |
| validate_question() | P2 | Question is missing the options field | ValueError | PASS |
| filter_questions() | P1 | Input is a string instead of a list | ValueError | PASS |
| filter_questions() | P3 | Difficulty is Extreme | ValueError | PASS |
| add_question() | A1 | Question contains empty text | ValueError | PASS |
| load_questions() | L3 | Empty JSON list | Returned empty list | PASS |
| load_questions() | L2 | Saved question has invalid category | ValueError | PASS |
| edit_question() | E1 | Updated question contains empty text | ValueError | PASS |
| edit_question() | E2 | Updated question ID differs from target | ValueError | PASS |
| get_question_stats() | S1 | Input is a string | ValueError | PASS |
| get_question_stats() | S3 | Empty question list | Returned zero total | PASS |

### Final Test Execution Summary

| Testing approach | Methods passed |
|---|---:|
| Functionality testing | 20 |
| Equivalence partitioning | 2 |
| Random-based testing | 2 |
| Branch-focused testing | 2 |
| Symbolic-guided / concolic-style testing | 15 |
| Total | 41 |

### Combined Coverage Results

Source file: question_manager.py

- Total statements: 92
- Missed statements: 0
- Branches measured: 54
- Partial branches: 0
- Combined coverage: 100%

All 41 automated test methods passed.

### Interpretation

The additional tests explore validation failures,
incorrect input types, missing question information,
and empty question banks.

Several symbolic conditions are tested within a
single test method. Therefore, the number of symbolic
paths listed is greater than the six additional
test methods.

The test cases were manually selected through symbolic
reasoning and executed with Python unittest.

This provides concrete execution evidence for the
symbolic paths, but does not represent automated
concolic constraint solving.

The 100% combined coverage result confirms that all
measured statements and branches were exercised.
It does not prove that every possible program path
has been tested.


---

# Final Verified Testing Results

## Automated Test Execution

All automated tests were executed using Python's unittest
framework in PyCharm.

| Testing technique | Tests passed | Combined coverage |
|---|---:|---:|
| Equivalence partitioning | 10 | 99% |
| Random-based testing | 6 | 95% |
| Branch-focused white-box testing | 9 | 99% |
| Symbolic-guided / concolic-style testing | 15 | 93% |
| Original functionality tests | 20 | Not measured separately here |
| **Total** | **60** | **100% overall** |

All 60 test methods passed successfully.

## Final Combined Coverage

Coverage was measured against question_manager.py
using coverage.py with branch measurement enabled.

| Measurement | Result |
|---|---:|
| Statements | 92 |
| Missed statements | 0 |
| Branches measured | 54 |
| Partially covered branches | 0 |
| Combined coverage | 100% |

## Interpretation

The four individual testing techniques achieved coverage
results of 99%, 95%, 99% and 93%.

These percentages represent combined statement-and-branch
coverage of question_manager.py, rather than branch-only
coverage.

The average reported coverage across the four individual
techniques was 96.5%.

The full suite achieved 100% combined coverage, showing
that all measured statements and branches were exercised.

However, full coverage does not guarantee that every
possible execution path or defect has been identified.

## Symbolic and Concolic Testing Limitations

The symbolic-guided tests were designed by analysing
conditions and selecting concrete inputs to exercise
different execution paths.

The testing was performed manually using Python unittest.
No automated symbolic constraint solver was used.

This approach provides evidence of path exploration,
but should not be described as automated concolic execution.

## Historical Results

Earlier sections of this document record intermediate
testing milestones of 29, 35 and 41 test methods.

Those results have been superseded by the final verified
result of 60 passing tests and 100% combined coverage.
