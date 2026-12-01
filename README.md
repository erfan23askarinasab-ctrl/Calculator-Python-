# Python Switch-Case Calculator

A simple command-line calculator written in Python. It uses `match-case` (Python's switch-style selection structure) to choose which arithmetic operation to perform.

## Features

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)
- Handles division by zero
- Handles invalid number input and unknown operators

## Requirements

- Python 3.10 or newer (`match-case` was introduced in Python 3.10)

## How to run

```bash
python calculator.py
```

## Example

```text
=== Simple Python Calculator ===
Operations: +  -  *  /
Enter the first number: 12
Choose an operation (+, -, *, /): *
Enter the second number: 3
Result: 36.0
```

## How it works

1. The program asks the user for two numbers and an operator.
2. `match operator:` checks which operator was entered.
3. Each `case` handles one operation:
   - `case "+":` adds the numbers.
   - `case "-":` subtracts the second number from the first.
   - `case "*":` multiplies the numbers.
   - `case "/":` divides after checking that the second number is not zero.
4. `case _:` is the default branch. It runs if the operator is not supported.
5. `try-except` catches invalid numeric input so the program does not crash.

## Note

Python's `match-case` statement requires Python 3.10 or newer.
