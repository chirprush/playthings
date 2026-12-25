import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.size"] = 12
plt.rcParams["font.family"] = "Latin Modern Roman"
plt.rcParams["mathtext.fontset"] = "cm"

def seq(n, start):
    a = [start]

    for i in range(n - 1):
        t = np.random.normal(0, 0.2)
        a.append(a[-1] * (1 + t))

    return np.array(a)

N = 300

X = np.array(list(range(1, N + 1)))

for i in range(100):
    plt.plot(X, seq(N, 50))

plt.show()
