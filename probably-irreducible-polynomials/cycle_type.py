from sympy import primerange, Poly, factor_list
from sympy.abc import x
from random import choice

def cycle_type_p(f, p):
    factors = factor_list(Poly(f, modulus=p))[1]

    cycle_type = tuple(sorted(f[0].degree() for f in factors))

    return cycle_type

# Both are of degree 8
sneaky = x**8 - 3 * x**7 + 3 * x**6 - x**5 + 2 * x**4 - 3 * x**3 + x**2 + x + 1
reducible = (x - 7) * (x - 10) * (x ** 6 - 3 * x ** 3 - 3 * x + 4)

primes = list(primerange(2, 10 ** 6))
samples = 2500
count = 0

cycle_types = set()

sneaky_freq = {}
reducible_freq = {}

for _ in range(samples):
    p = choice(primes)

    sneaky_cycle = cycle_type_p(sneaky, p)
    reducible_cycle = cycle_type_p(reducible, p)

    cycle_types.add(sneaky_cycle)
    cycle_types.add(reducible_cycle)

    if sneaky_cycle not in sneaky_freq:
        sneaky_freq[sneaky_cycle] = 1
    else:
        sneaky_freq[sneaky_cycle] += 1

    if reducible_cycle not in reducible_freq:
        reducible_freq[reducible_cycle] = 1
    else:
        reducible_freq[reducible_cycle] += 1

cycle_types = sorted(list(cycle_types))

length = 0

for c in cycle_types:
    length = max(length, len(repr(c)))

print(" " * (length + 1) + "Sneaky    Reducible")
for c in cycle_types:
    print(repr(c) + " " * (length - len(repr(c))), end=" ")

    sneaky_density = 0
    if c in sneaky_freq:
        sneaky_density = sneaky_freq[c] / samples

    reducible_density = 0
    if c in reducible_freq:
        reducible_density = reducible_freq[c] / samples

    print(f"{sneaky_density:0.4f}    {reducible_density:0.4f}")

print()

print("Sneaky:", sneaky)
print("Reducible:", reducible)
