import numpy as np

support = (15, 100)

sample_size = 94
target_mean = 76.66
target_med = 82
target_std = 20.32

def score(X):
    mean = np.mean(X)
    med = np.median(X)
    std = np.std(X)

    return 2 * (mean - target_mean) ** 2 + 4 * (std - target_std) ** 2 + (med - target_med) ** 2

def perturb(X):
    i = np.random.randint(sample_size - 2) + 2
    X[i] = np.random.randint(support[0], support[1] + 1)

def calc_stat(X):
    return np.percentile(X, 25)

total_samples = 100000
burnin_samples = 10000

stats = np.zeros(total_samples - burnin_samples)

X = np.random.randint(support[0], support[1] + 1, sample_size)
X[0] = 100
X[1] = 15
cur_score = score(X)

# Maybe play around with these
temperature = 7
cooling = 0.99

for i in range(total_samples):
    X_new = np.copy(X)
    perturb(X_new)

    new_score = score(X_new)
    # print(f"Score {i + 1}: {new_score}")

    p_acc = np.exp(-(new_score - cur_score) / temperature)

    if new_score < cur_score or np.random.uniform() < p_acc:
        X = X_new
        cur_score = new_score

    if i >= burnin_samples:
        stats[i-burnin_samples] = calc_stat(X)

    # Reasonable cutoff for cooling period
    temperature = max(temperature * cooling, 1e-4)

print(X)
print(score(X))
print(calc_stat(X))
print(np.mean(stats))
