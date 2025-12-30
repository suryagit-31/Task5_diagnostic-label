# Simple Rule-Based Diagnostic Logic -TASK 5

## Objective

This project demonstrates basic logical reasoning using a simple rule-based approach in Python.  
It classifies inputs into risk categories using `if-else` conditions.

---

## Description

The program takes two numerical inputs:

- **intensity_score** – represents the severity or strength of a signal
- **region_size** – represents the size of the affected region

Based on predefined domain thresholds, the program returns one of the following labels:

- **Normal**
- **Needs Review**
- **High Risk**

---

## File

- `diagnostic_label.py` – contains the rule-based diagnostic logic and dynamic user input handling.

---

## Rules Used

- **Normal**

  - intensity_score < 40
  - region_size < 30

- **High Risk**

  - intensity_score > 70
  - region_size > 60

- **Needs Review**
  - All other cases

These thresholds are domain-defined and used only to demonstrate rule-based logic.

---

## How to Run

1. Ensure Python 3 is installed.
2. Open a terminal in the project directory.
3. Run the program:

```bash
python diagnostic_label.py
```
