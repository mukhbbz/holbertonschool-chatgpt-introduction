#!/usr/bin/python3
import sys


def factorial(n):
    """
    Function description:
        Computes the factorial of a non-negative integer using recursion.
        The factorial of n (written n!) is the product of all positive
        integers from 1 up to n, and 0! is defined as 1.

    Parameters:
        n (int): A non-negative integer whose factorial is to be computed.

    Returns:
        int: The factorial of n. Returns 1 when n is 0.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


f = factorial(int(sys.argv[1]))
print(f)
