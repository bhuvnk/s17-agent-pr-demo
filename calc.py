"""Tiny calculator helpers."""


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    """Return a * b."""
    return a * b


def divide(a, b):
    """Return a / b; raise ValueError on zero divisor."""
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def power(a, b):
    """Return a raised to the power b."""
    return a ** b
