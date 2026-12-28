# Week 1 Learning Report — Adobe India Hackathon / Student Challenges

---

## 1. Program Introduction

This report documents the activities, technical verification, programming exercises, and learning outcomes completed during **Week 1 (Days 1–5)** of the **Adobe India Hackathon / Student Challenges** program. Week 1 establishes the foundational software development workflow, core Python programming fluency, logical problem-solving discipline, and Git/GitHub version-control practices required for subsequent engineering challenges.

---

## 2. Adobe India Hackathon / Student Challenges

- **Organizer:** Adobe
- **Program:** Adobe India Hackathon / Student Challenges
- **Purpose:** Build practical, verified software engineering skills through structured weekly deliverables, executable code notebooks, reproducible environment setup, and transparent documentation on GitHub.

---

## 3. Challenge 2

- **Assigned Challenge:** **Challenge 2**
- **Focus:** Foundational programming, logical reasoning, development environment setup, Python core concepts, conditional/loop problem solving, and Git-based project submission.

---

## 4. Domain 2 – Software Development & Cloud Technologies

- **Domain:** **Domain 2 – Software Development & Cloud Technologies**
- **Primary Language:** Python 3.13
- **Core Tooling:** Visual Studio Code, PyCharm, Jupyter Notebook / `nbconvert`, Git, and GitHub.

---

## 5. Week 1 – Days 1–5 Overview

| Day | Module / Deliverable | Artifact Path | Current Status |
| :---: | :--- | :--- | :--- |
| **Day 1** | Baseline Assessment (Fundamentals, Logic & Basic Exercises) | [`Day1/Day1_Baseline_Assessment.ipynb`](Day1/Day1_Baseline_Assessment.ipynb) | Reference bank & code execution **Verified**; student unassisted score **Pending** |
| **Day 2** | IDE, Python Runtime, Jupyter & Git Setup | [`Day2/Day2_Environment_Setup.md`](Day2/Day2_Environment_Setup.md), [`Day2/hello_adobe.py`](Day2/hello_adobe.py) | **Completed & Verified** |
| **Day 3** | Variables, Data Types, Operators & Input/Output | [`Day3/Day3_Variables_DataTypes_InputOutput.ipynb`](Day3/Day3_Variables_DataTypes_InputOutput.ipynb) | **Completed & Verified** (13/13 code cells) |
| **Day 4** | Five Conditional and Loop Exercises | [`Day4/Day4_Conditional_Loop_Exercises.ipynb`](Day4/Day4_Conditional_Loop_Exercises.ipynb) | **Completed & Verified** (5/5 exercises, 6/6 code cells) |
| **Day 5** | Academic Week 1 Learning Report & Repository Push | [`Week1_Learning_Report.md`](Week1_Learning_Report.md) | **Completed & Verified** |

---

## 6. Learning Objectives

1. Diagnose baseline readiness in programming fundamentals, logical reasoning, and basic Python problem solving.
2. Inspect, configure, and verify a working Python, IDE, Jupyter Notebook, and Git development environment.
3. Understand Python variables, core scalar data types (`int`, `float`, `str`, `bool`), type checking, casting, operators, `input()`, and `print()`.
4. Translate problem statements into step-by-step algorithms and implement verified conditional and loop-based Python programs with edge-case handling.
5. Maintain clean, reproducible technical documentation, genuine supporting execution evidence, and structured Git/GitHub version control.

---

## 7. Day-wise Activities

### Day 1 — Baseline Assessment
- Built a 20-question diagnostic assessment split across **Part A** (Programming Fundamentals, 7 marks), **Part B** (Logical Reasoning, 8 marks), and **Part C** (Basic Programming Exercises, 5 marks).
- Provided reference answers and executable Python verification cells covering identifiers, types, operators, precedence, input/output types, indentation, number/letter sequences, boolean logic, conditional/loop tracing, and 5 beginner coding problems.
- Included an interactive **Part D** self-assessment tracker that stays honestly unpopulated (`None`) until the student records their unassisted attempt.

### Day 2 — IDE, Runtime, Jupyter & Git Verification
- Audited the local Windows 11 system (`Windows-11-10.0.26300-SP0`, AMD64).
- Identified and verified **Python 3.13.0** (`C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe`) and `pip 24.2`, distinguishing it from the Windows Store execution alias stub.
- Confirmed IDE installations: **Visual Studio Code 1.150.0** and **JetBrains PyCharm 2025.1.1.1**.
- Installed the missing Jupyter stack (`ipykernel 7.4.0`, `nbconvert 7.18.0`, `nbformat 5.11.1`, `notebook 7.7.0`, `jupyterlab 4.7.0`, `nbclient 0.11.0`, `IPython 9.19.1`).
- Located and verified **Git 2.47.3.windows.1** (bundled via GitHub Desktop 3.5.2) along with global configuration (`user.name=AkashIT1106`, `user.email=akashaaksss@gmail.com`).
- Wrote and executed a standalone Python verification script (`Day2/hello_adobe.py`).
- Checked the remote repository `https://github.com/AkashIT1106/ADOBE-INDIA.git` via `git ls-remote` before initializing local Git.

### Day 3 — Variables, Data Types, Operators & I/O
- Created an interactive 28-cell notebook covering all 13 curriculum topics: variables, `int`, `float`, `str`, `bool`, type checking, implicit/explicit type conversion (with `ValueError` handling), arithmetic/comparison/logical operators, `input()` (demonstrated safely for headless execution via `unittest.mock.patch`), `print()` formatting, and 4 applied exercises (Celsius→Fahrenheit, Simple Interest, Rectangle Area/Perimeter, and Student Marks Summary).

### Day 4 — Five Conditional and Loop Exercises
- Implemented all 5 required exercises in an 18-cell notebook with problem statements, pseudocode algorithms, modular Python functions, step-by-step explanations, actual execution outputs, standard test cases, and boundary/error edge-case validation.

### Day 5 — Learning Report, Validation & GitHub Publication
- Exported verbatim notebook stdout logs and an automated zero-error validation summary to `Evidence/`.
- Compiled this report and `README.md`, organized the repository structure cleanly, verified `.gitignore` excludes caches/credentials, committed with `"Complete Adobe India Challenge 2 Week 1 Tasks"`, and pushed to GitHub.

---

## 8. Baseline Assessment Details and Results

| Section | Focus Area | Questions | Max Marks | Reference Code Status | Student Personal Score |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Part A | Programming Fundamentals | Q1–Q7 | 7 | Verified (`4/4` notebook cells passed) | **Pending Student Participation** |
| Part B | Logical Reasoning | Q8–Q15 | 8 | Verified | **Pending Student Participation** |
| Part C | Basic Programming Exercises | Q16–Q20 | 5 | Verified (all assertions passed) | **Pending Student Participation** |
| **Total** | **Baseline Diagnostic** | **20** | **20** | **Verified** | **Pending (`None`)** |

> **Integrity Statement:** In compliance with academic integrity guidelines, **no personal baseline score was fabricated**. Reference answers and executable verification outputs are saved in [`Day1/Day1_Baseline_Assessment.ipynb`](Day1/Day1_Baseline_Assessment.ipynb) and [`Evidence/baseline/day1_baseline_verification_log.txt`](Evidence/baseline/day1_baseline_verification_log.txt). The student should attempt Q1–Q20 independently, record actual marks in Part D, and re-run the cell to obtain genuine strengths and improvement areas.

---

## 9. Environment Setup and Verification

| Tool / Component | Verified Version | Status |
| :--- | :--- | :---: |
| Operating System | `Windows-11-10.0.26300-SP0` (AMD64) | Verified |
| Python Runtime | `Python 3.13.0` (`MSC v.1941 64 bit`) | Verified |
| pip | `pip 24.2` | Verified |
| Jupyter Notebook / Lab | `notebook 7.7.0`, `jupyterlab 4.7.0` | Installed & Verified |
| Jupyter Execution Tools | `ipykernel 7.4.0`, `nbconvert 7.18.0`, `nbclient 0.11.0`, `nbformat 5.11.1`, `IPython 9.19.1` | Installed & Verified |
| Visual Studio Code | `1.150.0` (x64) | Verified |
| JetBrains PyCharm | `2025.1.1.1` | Detected |
| Git | `git version 2.47.3.windows.1` (GitHub Desktop 3.5.2) | Verified |

Full terminal outputs are recorded in [`Evidence/environment/environment_inspection_log.txt`](Evidence/environment/environment_inspection_log.txt).

---

## 10. Python Programming Concepts Learned

1. **Variables & Dynamic Typing:** `snake_case` naming rules, multiple assignment, Pythonic swapping (`a, b = b, a`), dynamic type binding.
2. **Core Scalar Types:** Arbitrary-precision `int`, IEEE 754 `float` (and binary precision nuance `0.1 + 0.2`), immutable Unicode `str` (slicing, methods, f-strings), and `bool` truthiness.
3. **Type Inspection & Conversion:** `type()` vs `isinstance()`, noting `bool` subclasses `int`, implicit widening vs explicit casting (`int()`, `float()`, `str()`, `bool()`), truncation vs rounding, and catching `ValueError`.
4. **Operators:** Arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), compound assignment, chained comparisons, and short-circuit boolean logic (`and`, `or`, `not`).
5. **Input / Output:** `input()` always returning `str`, converting safely for arithmetic, and `print()` customization (`sep`, `end`, f-string alignment and numeric precision).
6. **Control Flow & Loops:** Mutually exclusive `if / elif / else` branches, sequential `if` updates, `for` loops with `range(start, stop)` (exclusive upper bound), accumulators, and defensive input validation (`TypeError` / `ValueError`).

---

## 11. Five Conditional and Loop Exercises

All five exercises in [`Day4/Day4_Conditional_Loop_Exercises.ipynb`](Day4/Day4_Conditional_Loop_Exercises.ipynb) were implemented as reusable functions and validated with standard and edge-case assertions:

| # | Exercise | Construct Used | Edge Cases Tested | Result |
| :---: | :--- | :--- | :--- | :---: |
| 1 | Check if a number is positive, negative, or zero | `if / elif / else` | `-0.0`, `±0.0001`, `±10**18` | **PASS** |
| 2 | Check if a number is even or odd | `if / else` + `%` | `0`, `-4`, `-9`, `10**25 + 1`, `TypeError` on `float`/`bool`/`str` | **PASS** |
| 3 | Find the largest among three numbers | Sequential `if` | All negative `(-5,-2,-9)`, all equal `(7,7,7)`, tie `(10,10,3)`, close floats `(2.5,2.51,2.49)` | **PASS** |
| 4 | Print multiplication table using a loop | `for` loop + `range` | `n=7 (1..10)`, `n=-3 (1..5)`, `n=0`, `limit=0`, `ValueError` on `limit=-2` | **PASS** |
| 5 | Sum of first `N` natural numbers using a loop | `for` loop accumulator | `N=0, 1, 5, 10, 100, 1000`, Gauss cross-check `N(N+1)//2`, `ValueError` on `-5`, `3.5`, `True` | **PASS** |

---

## 12. Execution Results

Automated notebook validation ([`Evidence/execution/notebook_validation_summary.txt`](Evidence/execution/notebook_validation_summary.txt)) confirmed every single notebook cell executed cleanly with **zero errors**:

| Deliverable | Total Cells | Markdown | Code Cells Executed | Errors | Evidence Log |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Day1/Day1_Baseline_Assessment.ipynb` | 11 | 7 | **4 / 4** | **0** | [`Evidence/baseline/day1_baseline_verification_log.txt`](Evidence/baseline/day1_baseline_verification_log.txt) |
| `Day3/Day3_Variables_DataTypes_InputOutput.ipynb` | 28 | 15 | **13 / 13** | **0** | [`Evidence/execution/day3_notebook_execution_log.txt`](Evidence/execution/day3_notebook_execution_log.txt) |
| `Day4/Day4_Conditional_Loop_Exercises.ipynb` | 18 | 12 | **6 / 6** | **0** | [`Evidence/execution/day4_exercises_test_log.txt`](Evidence/execution/day4_exercises_test_log.txt) |
| `Day2/hello_adobe.py` | — | — | Standalone script executed | **0** | [`Evidence/execution/day2_script_execution_log.txt`](Evidence/execution/day2_script_execution_log.txt) |
| **Total (Notebooks)** | **57** | **34** | **23 / 23** | **0** | **ALL PASSED** |

---

## 13. Problems Encountered and Solutions

| # | Problem Encountered | Root Cause | Solution Applied |
| :---: | :--- | :--- | :--- |
| 1 | `python` command failed / returned Windows Store alias | `WindowsApps\python.exe` stub preceded Python 3.13 on `PATH` | Used explicit path `C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe` and documented adding it to User `PATH` |
| 2 | `git` command not found in terminal | Standalone Git for Windows was not installed on system `PATH` | Located and verified bundled Git `2.47.3.windows.1` inside GitHub Desktop `3.5.2` |
| 3 | Jupyter Notebook was not installed | Fresh Python 3.13 environment only contained `pip 24.2` | Installed `ipykernel`, `nbconvert`, `nbformat`, and `notebook` via `pip` and verified all versions |
| 4 | `nbformat` `MissingIDFieldWarning` on initial notebook build | Generated nbformat 4.5 cells lacked explicit `id` fields | Updated notebook builder to assign deterministic unique `id` values to every cell |
| 5 | `input()` would block automated `nbconvert` execution | `nbconvert --execute` runs non-interactively without stdin | Demonstrated genuine `input()` logic using `unittest.mock.patch("builtins.input", ...)` clearly labelled as simulated stdin |
| 6 | Restricted write access to user `.ipython` directory during automated sandbox execution | Automated execution environment denied writing outside workspace/scratch | Configured `IPYTHONDIR`, `JUPYTER_RUNTIME_DIR`, and `JUPYTER_CONFIG_DIR` to temporary scratch paths so notebooks executed cleanly |

---

## 14. Skills Acquired

- Local Python 3.13, Jupyter Notebook, VS Code, and Git environment diagnostics and troubleshooting.
- Writing readable, PEP 8–compliant Python scripts and modular functions with type hints and docstrings.
- Designing algorithms prior to coding and verifying correctness with `assert`-based test suites and edge cases.
- Preventing subtle Python bugs (e.g., `bool` subclassing `int`, `0` vs negative numbers in max logic, `-0.0`, `input()` returning `str`, off-by-one `range()`).
- Producing honest, reproducible engineering documentation and maintaining a clean GitHub repository.

---

## 15. Learning Outcomes

Upon completing Week 1 (Days 1–5), all foundational technical targets for **Challenge 2, Week 1** have been established and verified:
- A working, documented development environment ready for Week 2+.
- Complete reference notebooks with 100% executed outputs and 0 errors (`23/23` code cells).
- Five thoroughly tested conditional and loop programs covering normal, boundary, and invalid-input cases.
- Transparent, verifiable evidence logs archived cleanly under `Evidence/`.
- A structured GitHub repository published to [`https://github.com/AkashIT1106/ADOBE-INDIA`](https://github.com/AkashIT1106/ADOBE-INDIA).

---

## 16. Conclusion

Week 1 successfully transitioned from environment verification to core Python syntax, data types, operators, I/O, conditionals, loops, automated testing, and Git/GitHub publishing. Every executable deliverable has been run and audited with zero errors, and all claims in this report correspond directly to genuine terminal logs and notebook outputs.

### Remaining Manual Actions for the Student
1. Independently attempt the 20 baseline questions in [`Day1/Day1_Baseline_Assessment.ipynb`](Day1/Day1_Baseline_Assessment.ipynb) and record your actual scores in **Part D**.
2. Optionally add Python 3.13 (`...\Python313` and `...\Python313\Scripts`) and Git to your Windows User `PATH` so `python`, `jupyter`, and `git` work directly in any terminal.
3. Optionally capture GUI screenshots of VS Code / Jupyter Notebook running locally if your academic submission portal explicitly requests visual screenshots alongside the terminal logs.
