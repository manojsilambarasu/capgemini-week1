# Week 1 Learning Report — Challenge 84: Sparkathon India (Capgemini)

- **Organizer:** Capgemini
- **Domain:** Domain 2 – Software Development & Cloud Technologies
- **Student:** Manoj C S (`manojsilambarasu`)
- **Mandatory Task:** Create GitHub repository and record baseline results
- **Repository:** https://github.com/manojsilambarasu/capgemini-week1

> **Honesty & AI Disclosure:** Starter Python scripts, documentation templates, and initial test logs in this repository were prepared with assistance from an AI coding assistant. Day 1 baseline answers, honest scores, personal reflections, and visual screenshots are **not** fabricated and remain pending completion by the student.

---

## Day 1: Baseline Assessment (Programming & Logic)

**Status:** Pending student completion — **Score:** Pending (`__/10`)

Answer these 10 questions yourself without looking up the answers first, then score honestly:

1. What is a **variable** in programming, and why do we give variables clear names?
   - *Your answer:* *(pending)*
2. Name the four basic Python data types used in Day 3 and give one example of each.
   - *Your answer:* *(pending)*
3. What is the difference between `=` and `==` in Python?
   - *Your answer:* *(pending)*
4. What will `10 // 3` and `10 % 3` evaluate to in Python?
   - *Your answer:* *(pending)*
5. When would you use `if / elif / else` instead of separate `if` statements?
   - *Your answer:* *(pending)*
6. What is the difference between a `for` loop and a `while` loop?
   - *Your answer:* *(pending)*
7. What does `int(input("Age: "))` do if a user types `"abc"`? How can we prevent a crash?
   - *Your answer:* *(pending)*
8. What is the difference between a **syntax error** and a **logic error**?
   - *Your answer:* *(pending)*
9. Why is **Git** useful when building a software project?
   - *Your answer:* *(pending)*
10. Write pseudocode (3–5 short lines) to find the largest of three numbers `a`, `b`, and `c`.
    - *Your answer:* *(pending)*

---

## Day 2: IDE, Runtime & Git Setup Verification

- **Environment proof:** [evidence/environment_check.txt](evidence/environment_check.txt)

| Tool | Role | Status | Version Verified |
| :--- | :--- | :--- | :--- |
| VS Code | IDE / Code Editor | Installed | `1.151.1` |
| Python (via `py`) | Runtime | Installed | `3.14.0` (`pip 25.2`) |
| Git | Version Control | Installed | `2.53.0.windows.1` |

*Note:* Plain `python` currently resolves to the Microsoft Store alias on this PC, so `py` is used in PowerShell commands.

---

## Day 3: Variables, Data Types & Input/Output

- **Program:** [day3_variables_io.py](day3_variables_io.py)
- **What it does:** Collects a developer practice profile (`str` name & city, `int` daily minutes, `float` days/week, `bool` Git status), validates each input against empty strings, non-numbers, and out-of-range values, and prints the summary with each variable's Python type (`type(x).__name__`).

---

## Day 4: Five Conditional & Loop Exercises

- **Program:** [day4_conditionals_loops.py](day4_conditionals_loops.py)

| # | Exercise | Concept Used | Validation |
| :--- | :--- | :--- | :--- |
| 1 | Positive, Negative, or Zero | `if / elif / else` | Rejects non-numeric input |
| 2 | Grade Calculator (0–100) | `if / elif / else` | Rejects non-numeric and out-of-range marks |
| 3 | Factorial Calculator | `for` loop | Accepts whole numbers `0–20` only |
| 4 | Prime Number Checker | `for` loop + `break` | Handles integers `<= 1` and rejects non-integers |
| 5 | Fibonacci Sequence | `while` loop | Accepts `1–30` terms only |

---

## Day 5: GitHub Repository & Verification Summary

- **Actual test log:** [evidence/test_results.txt](evidence/test_results.txt)

| Test Case | Input | Result |
| :--- | :--- | :--- |
| `day3_variables_io.py` (valid) | `Manoj`, `Chennai`, `45`, `5.5`, `yes` | Pass — `247.5 min (4.12 hrs)`, types printed |
| `day3_variables_io.py` (invalid) | empty name | Pass — rejected cleanly |
| `day3_variables_io.py` (invalid) | minutes `900` | Pass — rejected out-of-range value |
| `day3_variables_io.py` (invalid) | days `abc` | Pass — rejected non-numeric input |
| `day3_variables_io.py` (invalid) | Git answer `yep` | Pass — rejected invalid yes/no input |
| `day4_conditionals_loops.py` (all 5 valid) | `a`, `-7.5`, `82`, `5`, `17`, `8` | Pass — Negative, Grade B, `5! = 120`, 17 prime, 8 Fibonacci terms |
| `day4_conditionals_loops.py` (invalid menu) | `z` | Pass — rejected cleanly |
| `day4_conditionals_loops.py` (Ex1–Ex5 invalid) | `abc`, `105`, `-3`, `4.2`, `0` | Pass — all 5 rejected cleanly with exit code 0 |

---

## Personal Reflection (Student to Fill In)
- **One thing I learned this week:** *(pending)*
- **One thing that was confusing or challenging:** *(pending)*
- **Goal for Week 2:** *(pending)*

## Screenshots Still to Add
See [evidence/README.md](evidence/README.md) for the exact screenshots to capture and commit.
