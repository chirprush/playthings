from sympy import primerange, Poly
from sympy.abc import x
from random import choice

def irr_mod_p(f_, p):
    return Poly(f_, x, modulus=p).is_irreducible

# expr = x ** 5 - 4*x ** 4 + 2*x ** 3 - 6*x ** 2 + x + 9
# expr = x ** 6 - 8 * x ** 3 + 9 * x ** 2 - 6
# expr = x**11 - 4*x**10-25*x**9+81*x**8+237*x**7-562*x**6-1010*x**5+1574*x**4+1805*x**3-1586*x**2-847*x+579
# expr = x**8 - 72 * x**6 + 180 * x**4 - 144 * x**2 + 36
# expr = x**8 - 3 * x**7 + 22 * x**6 - 60 * x**5 + 201 * x**4 - 450 * x**3 + 1528 * x**2 - 3069 * x + 4561
# x^8 - 3 * x^7 + 22 * x^6 - 60 * x^5 + 201 * x^4 - 450 * x^3 + 1528 * x^2 - 3069 * x + 4561
# (x-7)(x^7 + x^3 + 1)
expr = x**5 + 531888*x**4 + 85324*x**3 + 418700*x**2 + 289687*x + 288649

primes = list(primerange(2, 10 ** 6))
smallest = 10 ** 6
samples = 5000
count = 0

for _ in range(samples):
    p = choice(primes)

    if irr_mod_p(expr, p):
        smallest = min(smallest, p)
        count += 1

print("Density of irreducible:", count / samples)
print("Smallest p:", smallest)
