from sympy import sieve, mobius
from math import log, pi

def mertens(N):
    return sum(mobius(k) for k in range(1, N+1))

# N = 10000000 yields 1.9261173530354383
N = 1000000 
s = sum(sieve.totientrange(1, N))
print("Exponent:", log(s) / log(N))
# The ratio approaches what looks like 18/pi^4
print("Ratio:", s / (pi ** 2 / 6 * N ** 2))
print()

N = 20
s = sum(sieve.totientrange(1, N+1))
s_ = sum(k * mertens(N // k) for k in range(1, N+1))
s__ = sum((N // k) * (N // k + 1) // 2 * mobius(k) for k in range(1, N+1))
# Just checking that these are the same
print(s, s_, s__)
