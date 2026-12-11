*This repository has been created as part of the 42 curriculum by kisella.*

# 🐍 Python Piscine — 42 Modules

## 💜 Description

This repository gathers all projects and exercises from the **42 Python curriculum**, completed by **Louise** (`kisella`).

Designed as a progressive journey from basic syntax to object-oriented design, data manipulation, error handling, and functional programming, each module explores core Python concepts through practical, real-world scenarios.

| Module | Project Name | Core Concepts | Status |
| ----- | ----- | ----- | ----- |
| **Module 00** | *Growing Code* | Basic syntax, I/O, conditionals, loops, recursion, type annotations | ✅ Completed |
| **Module 01** | *Garden Data / OOP Basics* | Classes, methods, encapsulation, object lifecycle | ✅ Completed |
| **Module 02** | *Error Handling & Robustness* | Exceptions (`try`/`except`), custom errors, defensive programming | 🔄 In Progress |
| **Module 03** | *Data Structures & Collections* | Lists, tuples, sets, dictionaries, comprehensions | ⏳ Upcoming |
| **Module 04** | *File I/O & Streams* | Context managers (`with`), file parsing, serialization | ⏳ Upcoming |
| **Module 05+** | *Advanced Python & Paradigms* | Decorators, generators, iterators, functional patterns | ⏳ Upcoming |

---

## ☕ Instructions

### 🌸 Prerequisites & Environment

All exercises adhere strictly to modern Python standards:

* **Python Version:** `Python 3.10+`
* **Linter:** `flake8` (PEP 8 style compliance)
* **Static Type Checker:** `mypy` (required starting from Module 00 — Exercise 7)

### 💜 Installation & Verification

Clone the repository:

```bash
git@github.com:LouiseLoveYou/All-the-python-module.git
cd <your-repo-name>
```

Check code style and type annotations:

```bash
flake8 .
mypy .
```

### ✨ Running Exercises

Each module provides a `main.py` helper script designed to import and test individual exercise functions automatically:

```bash
cd python_module_00
python3 main.py
```

*Note: Individual exercise files contain strictly the requested function definitions without `if __name__ == "__main__":` blocks or top-level execution code.*

---

## 📜 Repository Structure

```text
.
├── README.md
├── python_module_00/              # Growing Code — Python Fundamentals
│   ├── ex0/
│   │   └── ft_hello_garden.py
│   ├── ex1/
│   │   └── ft_garden_name.py
│   ├── ex2/
│   │   └── ft_plot_area.py
│   ├── ex3/
│   │   └── ft_harvest_total.py
│   ├── ex4/
│   │   └── ft_plant_age.py
│   ├── ex5/
│   │   └── ft_water_reminder.py
│   ├── ex6/
│   │   ├── ft_count_harvest_iterative.py
│   │   └── ft_count_harvest_recursive.py
│   └── ex7/
│       └── ft_seed_inventory.py
├── python_module_01/              # Next module...
└── ...
```

---

## 🌱 Module Breakdown

### 🔮 Module 00 — Growing Code (*Python Fundamentals Through Garden Data*)

Introduction to Python's fundamental syntax and semantics through community garden management scenarios.

| Exercise | File(s) | Concept Covered | Description |
| ----- | ----- | ----- | ----- |
| **Ex00** | `ft_hello_garden.py` | Output (`print()`) | Displays a welcome message to the garden community. |
| **Ex01** | `ft_garden_name.py` | Input & Strings | Prompts for a garden name and prints its growth status. |
| **Ex02** | `ft_plot_area.py` | Type Casting (`int()`) | Calculates the area of a rectangular garden plot from user dimensions. |
| **Ex03** | `ft_harvest_total.py` | Arithmetic & Accumulation | Sums vegetable harvest weights across three separate days. |
| **Ex04** | `ft_plant_age.py` | Conditionals (`if`/`else`) | Evaluates if a plant is ready for harvest ($> 60$ days). |
| **Ex05** | `ft_water_reminder.py` | Threshold Logic | Checks days since last watering and alerts if $> 2$ days. |
| **Ex06** | `ft_count_harvest_iterative.py`<br>`ft_count_harvest_recursive.py` | Loops vs. Recursion | Counts down days until harvest using both `range()` iteration and recursion. |
| **Ex07** | `ft_seed_inventory.py` | Type Annotations (`typing`) | Manages seed stock with strict type hints (`str`, `int`, `None`) validated by `mypy`. |

---

### 🎀 Module 01 — *(Template for upcoming module)*

*Summary and exercise table to be added upon completion.*

---

## 🕯️ Technical Considerations

* 💻 **Clean Function Isolation:** Every exercise file exposes only the exact function signature required by the subject—no global state or standalone script execution.
* 🛡️ **PEP 8 & Linting:** All files pass `flake8` without warnings or formatting violations.
* 🔢 **Static Typing:** Type hints (`-> None`, `str`, `int`, etc.) are progressively integrated and verified with `mypy`.
* 🌀 **Iterative & Recursive Equivalence:** Recursive implementations avoid side effects and match iterative outputs identically.

---

## 📜 Resources

* 📖 [Official Python 3 Documentation](https://docs.python.org/3/)
* 📖 [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)
* 📖 [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
* 🛠️ [Flake8 Documentation](https://flake8.pycqa.org/)
* 🔍 [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### 🔮 AI Usage

In accordance with the 42 AI guidelines, AI tools were used strictly as a learning companion and code-review assistant:

* **Concept Clarification:** Exploring Pythonic idioms, recursion depth considerations, and static typing rules (`mypy`).
* **Edge-Case & Style Review:** Double-checking PEP 8 compliance and string formatting edge cases.
* **Documentation:** Structuring and formatting this `README.md`.

*Every line of code across all exercises was written, tested, and understood independently.*

---

## 💜 Author

**Louise** 💜  
🎓 42 Student (Le Havre) — Login: `kisella`  
🐙 GitHub: [@LouiseLoveYou](https://github.com/LouiseLoveYou)

---

*Made with ☕, Python and cozy lofi vibes.* 🌙
