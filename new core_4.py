from math import gcd
from collections import Counter
import numpy as np
import matplotlib.pyplot as plt

# We need to define two basic functions to return all irreducible fractions on (0, 1) and the length of acontinued fraction.
def core4_fractions(Q):
    if Q < 2:
        raise ValueError("Q must be at least 2.")
    for q in range(2, Q + 1):
        for a in range(1, q):
            if gcd(a, q) == 1:
                yield a, q
def core4_coefficients(a, q):
    coefficients = []
    while a != 0:
        coefficient, remainder = divmod(q, a)
        coefficients.append(coefficient)
        q, a = a, remainder
    return coefficients
def core4_length(a, q):
    return len(core4_coefficients(a, q))

# As we have define the fibonacci function:
def core4_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
# Then we find the minimum denominator for each length.
def core4_minimum_denominators(Q):
    minimums = {}
    for a, q in core4_fractions(Q):
        k = core4_length(a, q)
        if k not in minimums:
            minimums[k] = (a, q)
    return minimums

print("Length | Minimum denominator | Fibonacci prediction")
minimums = core4_minimum_denominators(200)
for k in sorted(minimums):
    a, q = minimums[k]
    predicted = core4_fibonacci(k + 2)
    print(f"{k:6d} | {q:19d} | {predicted:20d}")
    assert q == predicted
# That's check that our derivation is correct.


