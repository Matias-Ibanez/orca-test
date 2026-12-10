import math


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference between a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b, raising ZeroDivisionError if b is zero."""
    return a / b


def power(a: float, b: float) -> float:
    """Return a raised to the power b in the real domain."""
    return math.pow(a, b)


def sqrt(a: float) -> float:
    """Return the real square root of a."""
    return math.sqrt(a)


def modulo(a: float, b: float) -> float:
    """Return a modulo b, raising ZeroDivisionError if b is zero."""
    return a % b
