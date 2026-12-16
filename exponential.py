"""Exponential operations for the calculator app.

Provides power, root, exponential, and logarithm helpers on top of the
basic arithmetic supported by calculator.py.

Usage:
    python exponential.py            # run a short demo
    from exponential import power, square_root, nth_root, exp, logarithm
"""

import math

MAX_EXPONENT = 1000


def power(base: float, exponent: float) -> float:
    """Return base raised to exponent.

    Raises:
        ValueError: if the exponent is too large for the result to stay finite.
    """
    if abs(exponent) > MAX_EXPONENT and (
        (exponent > 0 and abs(base) > 1)
        or (exponent < 0 and 0 < abs(base) < 1)
    ):
        raise ValueError(f"exponent too large (max {MAX_EXPONENT})")
    return base ** exponent


def square_root(value: float) -> float:
    """Return the square root of a non-negative number."""
    if value < 0:
        raise ValueError("square root requires a non-negative number")
    return math.sqrt(value)


def nth_root(value: float, degree: int) -> float:
    """Return the nth root of value.

    Odd-degree roots of negative numbers are supported
    (e.g. nth_root(-8, 3) == -2).

    Raises:
        ValueError: for even-degree roots of negatives or a zero degree.
    """
    if degree == 0:
        raise ValueError("root degree cannot be zero")
    if value < 0:
        if degree % 2 == 0:
            raise ValueError("even root of a negative number")
        return -((-value) ** (1 / degree))
    return value ** (1 / degree)


def exp(exponent: float) -> float:
    """Return e raised to exponent (Euler's number power)."""
    return math.exp(exponent)


def logarithm(value: float, base: float = math.e) -> float:
    """Return the logarithm of value in the given base (default: natural log).

    Raises:
        ValueError: if value <= 0, base <= 0, or base == 1.
    """
    if value <= 0:
        raise ValueError("logarithm requires a positive number")
    if base <= 0 or base == 1:
        raise ValueError("logarithm base must be positive and not equal to 1")
    return math.log(value, base)


if __name__ == "__main__":
    examples = [
        ("power(2, 10)", power(2, 10)),
        ("square_root(16)", square_root(16)),
        ("nth_root(-8, 3)", nth_root(-8, 3)),
        ("exp(1)", exp(1)),
        ("logarithm(100, 10)", logarithm(100, 10)),
    ]
    for label, result in examples:
        print(f"{label} = {result}")
