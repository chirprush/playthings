from sympy import primerange, divisors

a = 2
total = 0
counts = {}

for p in primerange(3, 1000000):
    total += 1

    for d in divisors(p - 1):
        if pow(a, d, p) == 1:
            mea = (p - 1) // d
            if mea in counts:
                counts[mea] += 1
            else:
                counts[mea] = 1

            break

for k in sorted(counts.keys()):
    print(f"freq[{k}] = {counts[k]/total}")
