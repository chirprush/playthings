from sklearn import linear_model
from sklearn.metrics import mean_absolute_error
import numpy as np
from math import sqrt

N = 1000
D = np.zeros((N, 2 * N), dtype=np.float64)

for i in range(N):
    for j in range(N):
        if (j+1) % (i+1) == 0:
            D[i][j] = 1.0

for i in range(N):
    D[i][N + i] = 1.0

target = np.ones(N, dtype=np.float64)

# Lasso: not so great of an estimation (especially for large alpha) since a lot
# of terms will be 0. In this case, we're focusing on sparsity too much over
# actually getting a good answer.
# lasso = linear_model.Lasso(alpha=0.01, fit_intercept=False)
# lasso.fit(D, target)
# 
# print(lasso.coef_)
# print(lasso.predict(D))

# l0 optimization (or at least, a heuristic, since l0 is NP-hard in general)
l0 = linear_model.OrthogonalMatchingPursuit(tol=0.1, fit_intercept=False)
# l0 = linear_model.OrthogonalMatchingPursuit(n_nonzero_coefs=10, fit_intercept=False)
l0.fit(D, target)

pred = l0.predict(D)
# print(l0.coef_)
# print(l0.predict(D))
print("Error:", N * mean_absolute_error(pred, target))
print("Non-zero:", np.sum(np.abs(l0.coef_) > 1e-8))
