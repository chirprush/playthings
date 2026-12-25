from sympy import symbols, gcd, Poly
from itertools import product
# from random import randint

x = symbols("x")

def irr_mod_p(f_, p):
    f = Poly(f_, modulus=p)
    trivial = Poly(1, x, modulus=p)
    n = f.degree()

    for i in range(1, n):
        g = Poly(x ** (p ** i) - x, modulus=p)
        if gcd(f, g) != trivial:
            return False

    return True

N = 5

irr_mod2_count = 0
irr_mod3_count = 0
irr_both_count = 0

for coef in product(range(6), repeat=N-1):
    expr = 0

    for i, a in enumerate(coef):
        expr += a * x ** i

    expr += x ** N

    is_irr_mod2 = irr_mod_p(expr, 2)
    is_irr_mod3 = irr_mod_p(expr, 3)

    irr_mod2_count += is_irr_mod2
    irr_mod3_count += is_irr_mod3
    irr_both_count += is_irr_mod2 and is_irr_mod3

total = 6 ** (N-1)

print("Total Polynomials:", 6 ** (N - 1))
print(irr_mod2_count, irr_mod3_count, irr_both_count)
print(irr_mod2_count / total, irr_mod3_count / total, irr_both_count / total)
