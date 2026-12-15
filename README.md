# Simple Calculator

A simple command-line calculator written in Python. No dependencies — uses only
the standard library.

## Requirements

- Python 3.8+

## Usage

Interactive mode:

```bash
python calculator.py
```

```
Simple Calculator
-----------------
Type an arithmetic expression and press Enter.
Supports + - * / // % ** and parentheses. Type 'help' or 'quit'.
calc> 2 + 3
5
calc> 2 * (3 + 4)
14
calc> quit
Goodbye!
```

Evaluate a single expression directly:

```bash
python calculator.py "10 / 4"
# 2.5
```

## Supported operations

| Operation     | Syntax   | Example      |
|---------------|----------|--------------|
| Addition      | `a + b`  | `2 + 3`      |
| Subtraction   | `a - b`  | `10 - 4`     |
| Multiplication| `a * b`  | `6 * 7`      |
| Division      | `a / b`  | `10 / 4`     |
| Floor division| `a // b` | `10 // 4`    |
| Modulo        | `a % b`  | `10 % 3`     |
| Exponent      | `a ** b` | `2 ** 10`    |

Parentheses and unary `+`/`-` are supported. Expressions are evaluated safely
via the `ast` module — arbitrary code cannot be executed.

## Running tests

```bash
python -m unittest test_calculator -v
```
