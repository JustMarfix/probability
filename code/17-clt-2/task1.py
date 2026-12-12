import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, skew, kurtosis

np.random.seed(123)
N = 100000                        # число экспериментов (шариков)
n_values = [1, 5, 10, 50, 100, 200]

# name: (генератор, E[X], D[X])
distributions = {
    "Uniform(0, 1)": (lambda size: np.random.uniform(0, 1, size), 1 / 2, 1 / 12),
    "Exp(1)":        (lambda size: np.random.exponential(1, size), 1, 1),
}

x = np.linspace(-4, 4, 400)
fig, axes = plt.subplots(2, len(n_values), figsize=(18, 6), sharex=True)
for row, (name, (sampler, mu, var)) in enumerate(distributions.items()):
    for col, n in enumerate(n_values):
        sums = sampler((N, n)).sum(axis=1)                 # N реализаций S_n
        z = (sums - n * mu) / np.sqrt(n * var)             # S_n^*
        ax = axes[row, col]
        ax.hist(z, bins=60, range=(-4, 4), density=True, alpha=0.6,
                color="steelblue", edgecolor="black")
        ax.plot(x, norm.pdf(x), "r-", lw=2)
        ax.set_title(f"{name}, n = {n}")
        print(f"{name:13s} n = {n:3d}: skew = {skew(z):+.3f}, "
              f"excess kurt = {kurtosis(z):+.3f}, "
              f"P(S* <= -1.645) = {np.mean(z <= -1.645):.4f} (N(0,1): 0.05)")
plt.tight_layout()
plt.show()
