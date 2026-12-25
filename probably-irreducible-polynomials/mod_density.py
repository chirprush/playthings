from sympy import symbols, gcd, Poly
from itertools import product
from random import randint

x = symbols("x")

def irr_mod_p(f_, p):
    return Poly(f_, x, modulus=p).is_irreducible

def monte_carlo_irr(n, p, samples):
    count = 0

    for _ in range(samples):
        expr = x ** n

        for i in range(n):
            expr += randint(0, p - 1) * x ** i

        count += irr_mod_p(expr, p)

    return count / samples

primes = [2, 3, 5, 7, 11, 13, 19, 23, 29, 31, 37]
samples = 5000

for p in primes:
    print(p, monte_carlo_irr(5, p, samples))
