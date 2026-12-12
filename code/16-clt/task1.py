import numpy as np
from scipy.stats import norm, gamma

# 50 партий, mu = 4, sigma = 1.5; P(175 <= S <= 190)
n, mu, sigma = 50, 4.0, 1.5
m, s = n * mu, sigma * np.sqrt(n)
a, b = (175 - m) / s, (190 - m) / s
print(f"z: [{a:.3f}, {b:.3f}]")
print(f"CLT: {norm.cdf(b) - norm.cdf(a):.4f}")

# Распределение примеси неизвестно -- проверим симуляцией на двух разных
# распределениях с теми же mu и sigma (гамма и равномерное)
np.random.seed(123)
N = 200000
k, theta = (mu / sigma) ** 2, sigma ** 2 / mu          # гамма: k*theta = 4, k*theta^2 = 2.25
w = sigma * np.sqrt(3)                                  # Uniform[mu - w, mu + w]
for name, X in [("Gamma", np.random.gamma(k, theta, (N, n))),
                ("Uniform", np.random.uniform(mu - w, mu + w, (N, n)))]:
    S = X.sum(axis=1)
    print(f"MC ({name:7s}): {np.mean((S >= 175) & (S <= 190)):.4f}")
