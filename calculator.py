#!/usr/bin/env python3
"""A simple command-line calculator.

Usage:
    python calculator.py            # interactive mode
    python calculator.py "2 + 3*4"  # evaluate a single expression
"""

import ast
import operator
import sys

MAX_EXPONENT = 1000

_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _eval_node(node):
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("only numbers are allowed")
        return node.value
    if isinstance(node, ast.BinOp):
        op_type = type(node.op)
        if op_type not in _OPERATORS:
            raise ValueError(f"unsupported operator: {op_type.__name__}")
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if op_type is ast.Pow and abs(right) > MAX_EXPONENT and abs(left) > 1:
            raise ValueError(f"exponent too large (max {MAX_EXPONENT})")
        return _OPERATORS[op_type](left, right)
    if isinstance(node, ast.UnaryOp):
        op_type = type(node.op)
        if op_type not in _UNARY_OPERATORS:
            raise ValueError(f"unsupported operator: {op_type.__name__}")
        return _UNARY_OPERATORS[op_type](_eval_node(node.operand))
    raise ValueError(f"unsupported expression: {type(node).__name__}")


def calculate(expression):
    """Safely evaluate an arithmetic expression.

    Supports +, -, *, /, //, %, ** , unary +/- and parentheses.

    Raises:
        ValueError: if the expression is invalid or disallowed.
        ZeroDivisionError: on division or modulo by zero.
    """
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except SyntaxError as exc:
        raise ValueError(f"invalid expression: {expression!r}") from exc
    return _eval_node(tree)


def _format(value):
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


BANNER = """\
Simple Calculator
-----------------
Type an arithmetic expression and press Enter.
Supports + - * / // % ** and parentheses. Type 'help' or 'quit'."""

HELP = """\
Examples:
  2 + 3        -> 5
  10 / 4       -> 2.5
  2 * (3 + 4)  -> 14
  2 ** 10      -> 1024
Commands:
  help   Show this message
  quit   Exit (also: q, exit, Ctrl-D)"""


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv:
        try:
            print(_format(calculate(" ".join(argv))))
        except (ValueError, ArithmeticError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        return 0

    print(BANNER)
    while True:
        try:
            line = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line.lower() in {"q", "quit", "exit"}:
            break
        if line.lower() == "help":
            print(HELP)
            continue
        try:
            print(_format(calculate(line)))
        except ZeroDivisionError:
            print("Error: division by zero")
        except (ValueError, ArithmeticError) as exc:
            print(f"Error: {exc}")

    print("Goodbye!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
