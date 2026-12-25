bound = 10^5
samples = 50000

P = primes(bound)

expr = (x^5 - 3*x - 1) * (x^5 - 3 * x^2 + 1)

degree = poldegree(expr)

split_count = 0
split_smallest = bound * bound

{
for (i = 1, samples,
    p = P[random(bound) + 1];

    l = matsize(factormod(expr, p))[1];

    if (l == degree,
        split_count = split_count + 1;
        split_smallest = min(split_smallest, p)
    )
)
}

print("Splitting density: ", 1.0 * split_count / samples)
print("Smallest splitting: ", split_smallest)
