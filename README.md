# Adobe India Hackathon / Student Challenges — Challenge 2 (Week 1)

This repository contains the completed **Week 1 (Days 1–5)** coursework, executable Jupyter notebooks, environment setup documentation, learning report, and genuine supporting terminal verification logs for **Adobe India Hackathon / Student Challenges — Challenge 2**.

---

## Program Details

| Field | Information |
| :--- | :--- |
| **Program** | Adobe India Hackathon / Student Challenges |
| **Challenge** | Challenge 2 |
| **Organizer** | Adobe |
| **Domain** | Domain 2 – Software Development & Cloud Technologies |
| **Duration** | Week 1 (Days 1–5) |
| **Primary Language** | Python 3.13 |
| **Repository** | [AkashIT1106/ADOBE-INDIA](https://github.com/AkashIT1106/ADOBE-INDIA) |

---

## Week 1 Objectives

1. **Day 1 — Baseline Assessment:** Build and verify a diagnostic question bank covering programming fundamentals, logical reasoning, and basic Python exercises, plus an honest self-assessment scorecard.
2. **Day 2 — Environment, Runtime & Git:** Inspect and verify Python, IDE availability (VS Code / PyCharm), Jupyter Notebook, and Git configuration; create and run a standalone Python script.
3. **Day 3 — Variables, Data Types & I/O:** Demonstrate variables, `int`, `float`, `str`, `bool`, type checking, type conversion, operators, `input()`, `print()`, and practice exercises with test cases.
4. **Day 4 — Conditional & Loop Exercises:** Solve five core programming exercises with problem statements, algorithms, modular Python implementations, explanations, outputs, test cases, and edge-case testing.
5. **Day 5 — Learning Report:** Compile a formal academic Week 1 learning report documenting verified activities, technical results, issues resolved, and outcomes.

---

## Technologies Used

- **Python** `3.13.0` (64-bit, Windows 11)
- **pip** `24.2`
- **Jupyter Notebook** `7.7.0` (`jupyterlab 4.7.0`, `ipykernel 7.4.0`, `nbconvert 7.18.0`, `nbformat 5.11.1`, `nbclient 0.11.0`, `IPython 9.19.1`)
- **Visual Studio Code** `1.150.0` (also detected: **PyCharm** `2025.1.1.1`)
- **Git** `2.47.3.windows.1` (bundled via GitHub Desktop 3.5.2) & **GitHub**

---

## Repository Structure

```text
ADOBE-INDIA/
│
├── README.md
├── Week1_Learning_Report.md
├── .gitignore
│
├── Day1/
│   └── Day1_Baseline_Assessment.ipynb
│
├── Day2/
│   ├── Day2_Environment_Setup.md
│   └── hello_adobe.py
│
├── Day3/
│   └── Day3_Variables_DataTypes_InputOutput.ipynb
│
├── Day4/
│   └── Day4_Conditional_Loop_Exercises.ipynb
│
└── Evidence/
    ├── README.md
    ├── environment/
    │   ├── environment_inspection_log.txt
    │   └── git_config_and_status_log.txt
    ├── baseline/
    │   └── day1_baseline_verification_log.txt
    └── execution/
        ├── day2_script_execution_log.txt
        ├── day3_notebook_execution_log.txt
        ├── day4_exercises_test_log.txt
        └── notebook_validation_summary.txt
```

---

## How to Run the Notebooks & Script

### Option 1: Using Jupyter Notebook
```powershell
# If python is on PATH:
python -m jupyter notebook

# On this Windows machine (full path before updating User PATH):
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe -m jupyter notebook
```
Open any `.ipynb` file inside `Day1/`, `Day3/`, or `Day4/` and choose **Kernel → Restart & Run All**.

### Option 2: Using VS Code
1. Open the repository folder in VS Code (`code .`).
2. Install/enable the **Python** and **Jupyter** extensions if prompted.
3. Open any `.ipynb` notebook, select the **Python 3.13.0** kernel, and click **Run All**.

### Option 3: Headless Execution via `nbconvert`
```powershell
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe -m nbconvert --to notebook --execute --inplace Day1/Day1_Baseline_Assessment.ipynb
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe -m nbconvert --to notebook --execute --inplace Day3/Day3_Variables_DataTypes_InputOutput.ipynb
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe -m nbconvert --to notebook --execute --inplace Day4/Day4_Conditional_Loop_Exercises.ipynb
```

### Running the Day 2 Standalone Python Script
```powershell
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe Day2/hello_adobe.py
```

---

## Key Deliverables & Quick Links

- [Day 1 — Baseline Assessment (`Day1_Baseline_Assessment.ipynb`)](Day1/Day1_Baseline_Assessment.ipynb)
- [Day 2 — Environment Setup Guide (`Day2_Environment_Setup.md`)](Day2/Day2_Environment_Setup.md) · [Verification Script (`hello_adobe.py`)](Day2/hello_adobe.py)
- [Day 3 — Variables, Data Types & I/O (`Day3_Variables_DataTypes_InputOutput.ipynb`)](Day3/Day3_Variables_DataTypes_InputOutput.ipynb)
- [Day 4 — Five Conditional & Loop Exercises (`Day4_Conditional_Loop_Exercises.ipynb`)](Day4/Day4_Conditional_Loop_Exercises.ipynb)
- [Day 5 — Week 1 Learning Report (`Week1_Learning_Report.md`)](Week1_Learning_Report.md)
- [Supporting Evidence Index (`Evidence/README.md`)](Evidence/README.md)

---

## Learning Outcomes

- Configured and verified a local Python 3.13 + Jupyter + VS Code + Git development workflow.
- Applied core Python fundamentals: dynamic typing, scalar types, casting, operator precedence, boolean logic, and formatted I/O.
- Designed, implemented, explained, and edge-case-tested conditional branching (`if/elif/else`) and iterative loop algorithms (`for` / `range`).
- Practiced transparent engineering documentation, automated verification, and version control with Git and GitHub.

---

## Academic Integrity Note

- All code cells, standalone script runs, and environment logs represent genuine executions captured on this machine.
- In `Day1/Day1_Baseline_Assessment.ipynb`, reference solutions are executed and verified, while the **personal unassisted student score** is honestly marked **`Pending Student Participation`** until completed independently.
- Supporting evidence in `Evidence/` consists of verbatim terminal logs (no fabricated GUI screenshots).
