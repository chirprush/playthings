from sympy import symbols, gcd, Poly
from itertools import combinations
from random import randint
from math import prod

x = symbols("x")

def red_mod_p(f_, p):
    return not Poly(f_, x, modulus=p).is_irreducible

def irr_int_z(f_):
    return Poly(f_, x).is_irreducible

N = 5
samples = 100

primes = [2, 3, 5, 7]

bound = prod(primes) - 1
combs = {}

for i in range(len(primes) + 1):
    for c in combinations(primes, i):
        combs[c] = (0, 0)

for _ in range(samples):
    expr = x ** N

    for i in range(N):
        expr += randint(0, bound) * x ** i

    print(expr)

    for c in combs:
        mods, irr_mods = combs[c]

        red_mod_all = all(red_mod_p(expr, p) for p in c)

        mods += red_mod_all
        irr_mods += irr_int_z(expr) and red_mod_all

        combs[c] = (mods, irr_mods)

print(combs)
