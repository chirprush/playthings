from sympy import symbols, gcd, Poly, primerange
from itertools import combinations
from random import randint, choice
from math import prod

x = symbols("x")

def red_mod_p(f_, p):
    return not Poly(f_, x, modulus=p).is_irreducible

def irr_int_z(f_):
    return Poly(f_, x).is_irreducible

N = 10
M = 30
samples = 100

primes = list(primerange(2, 1001))
selected = set()

while len(selected) < M:
    selected.add(choice(primes))

count_red = 0
count_irr_local_red = 0

for _ in range(samples):
    expr = x ** N

    for i in range(N):
        expr += randint(-10, 10) * x ** i

    locally_reducible = all(red_mod_p(expr, p) for p in selected)
    irreducible = irr_int_z(expr)

    count_red += locally_reducible
    count_irr_local_red += irreducible and locally_reducible

    if irreducible and locally_reducible:
        print(expr)

print(selected)
print(count_red, count_irr_local_red)
