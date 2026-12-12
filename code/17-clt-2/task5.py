import numpy as np
import matplotlib.pyplot as plt

np.random.seed(123)
n_values = [5, 10, 50, 100, 1000, 10000]


def bernoulli_walk(n, p=0.5):
    steps = 2 * np.random.binomial(1, p, n) - 1      # 2Y_i - 1 = +-1
    return np.concatenate([[0], np.cumsum(steps)])   # X_0, ..., X_n


def normal_walk(n):
    steps = np.random.normal(0, 1, n)
    return np.concatenate([[0], np.cumsum(steps)])


fig, axes = plt.subplots(2, len(n_values), figsize=(20, 6))
for col, n in enumerate(n_values):
    for row, (walk, name) in enumerate([(bernoulli_walk, "Bernoulli"),
                                         (normal_walk, "Normal")]):
        ax = axes[row, col]
        for _ in range(3):                          # три траектории
            ax.plot(np.arange(n + 1), walk(n), lw=0.8)
        k = np.arange(n + 1)
        ax.plot(k, 2 * np.sqrt(k), "k--", lw=0.8)   # коридор +-2 sqrt(k)
        ax.plot(k, -2 * np.sqrt(k), "k--", lw=0.8)
        ax.set_title(f"{name} walk, n = {n}")
plt.tight_layout()
plt.show()

# (iii) количественно: X_n / sqrt(n) для обоих блужданий ~ N(0, 1)
N, n = 10000, 1000
B = (2 * np.random.binomial(1, 0.5, (N, n)) - 1).sum(axis=1) / np.sqrt(n)
G = np.random.normal(0, 1, (N, n)).sum(axis=1) / np.sqrt(n)
for name, v in [("Bernoulli", B), ("Normal", G)]:
    print(f"{name:9s}: mean = {v.mean():+.4f}, var = {v.var():.4f}, "
          f"P(|X_n| <= sqrt(n)) = {np.mean(np.abs(v) <= 1):.4f}")
