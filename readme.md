# Simple Python Calculator

A straightforward, command-line calculator built using Python. This project loops continuously to allow the user to perform multiple basic arithmetic operations without restarting the program.

## Features

* **Core Math Operations:** Supports addition, subtraction, multiplication, and division.
* **Infinite Loop:** The program keeps running until you explicitly choose to exit.
* **Input Validation:** Prevents the program from crashing if a user inputs non-numeric characters.
* **Zero-Division Protection:** Safely handles cases where a user tries to divide by zero.

## Code Structure

The program is organized cleanly into modular functions:
* `add()`, `subtract()`, `multiply()`, and `divide()` handle the individual math operations.
* `calculator()` manages the main application loop, menu interface, and error handling.

> *Note: Code comments within the script were provided by Ibrahim Omer.*

## How to Run

1. Make sure you have Python installed on your system.
2. Save the script file (e.g., `calculator.py`).
3. Open your terminal or command prompt, navigate to the folder containing the file, and run:

```bash
python calculator.py