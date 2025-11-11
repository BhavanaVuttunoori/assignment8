# app/operations.py

"""
Module: operations.py

This module offers simple arithmetic helpers: addition, subtraction,
multiplication, and division. Each function accepts either int or float
values and returns the numeric result.

Public functions:
- add(a, b) -> Number: Return the sum of two numbers.
- subtract(a, b) -> Number: Return a minus b.
- multiply(a, b) -> Number: Return the product of two numbers.
- divide(a, b) -> float: Return the result of dividing a by b. Raises ValueError when b is zero.

These utilities are suitable for importing into other modules or exposing
via an API layer to perform basic numerical computations.
"""

from typing import Union

# Type alias for numeric inputs accepted by these functions
Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """
    Compute and return the sum of `a` and `b`.

    Parameters
    ----------
    a : int or float
        The first addend.
    b : int or float
        The second addend.

    Returns
    -------
    int or float
        The sum a + b.

    Examples
    --------
    >>> add(2, 3)
    5
    >>> add(2.5, 3)
    5.5
    """
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """
    Compute and return the difference when `b` is subtracted from `a`.

    Parameters
    ----------
    a : int or float
        The value to subtract from.
    b : int or float
        The value to subtract.

    Returns
    -------
    int or float
        The difference a - b.

    Examples
    --------
    >>> subtract(5, 3)
    2
    >>> subtract(5.5, 2)
    3.5
    """
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """
    Multiply two numbers and return the product.

    Parameters
    ----------
    a : int or float
        The first factor.
    b : int or float
        The second factor.

    Returns
    -------
    int or float
        The product a * b.

    Examples
    --------
    >>> multiply(2, 3)
    6
    >>> multiply(2.5, 4)
    10.0
    """
    return a * b


def divide(a: Number, b: Number) -> float:
    """
    Divide `a` by `b` and return the quotient as a float.

    Parameters
    ----------
    a : int or float
        Dividend.
    b : int or float
        Divisor.

    Returns
    -------
    float
        The result of a / b.

    Raises
    ------
    ValueError
        If `b` is zero, because division by zero is undefined.

    Examples
    --------
    >>> divide(6, 3)
    2.0
    >>> divide(5.5, 2)
    2.75
    >>> divide(5, 0)
    Traceback (most recent call last):
        ...
    ValueError: Division by zero is not allowed.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b
