import numpy as np

# X = Y - 1/2, X_{2k-1} = X, X_{2k} = -X
np.random.seed(123)
X = np.random.binomial(1, 0.5, 100000) - 0.5
for name, Xi in [("X_odd = X", X), ("X_even = -X", -X)]:
    print(f"{name:12s}: P(= -1/2) = {np.mean(Xi == -0.5):.4f}, "
          f"P(|X_i - X| > 0.5) = {np.mean(np.abs(Xi - X) > 0.5):.4f}")
# распределения совпадают (по распределению сходится),
# а |X_{2k} - X| = 1 всегда (по вероятности -- нет)
