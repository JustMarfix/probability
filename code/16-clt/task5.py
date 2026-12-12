import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, lognorm

np.random.seed(123)

# (i) E[ln X], D[ln X] для X ~ Uniform[0, 1]
L = np.log(np.random.uniform(0, 1, 10**6))
print(f"E[ln X] = {L.mean():.4f} (теория -1), D[ln X] = {L.var():.4f} (теория 1)")

# (ii) P_n = (X_1...X_n)^(1/sqrt(n)) * e^(sqrt(n)); считаем через логарифм,
# иначе произведение уходит в машинный ноль
N, n = 100000, 200
lnP = np.log(np.random.uniform(0, 1, (N, n))).sum(axis=1) / np.sqrt(n) + np.sqrt(n)
P = np.exp(lnP)
for a, b in [(0, 1), (0.5, 2), (1, 3)]:
    limit = norm.cdf(np.log(b)) - (norm.cdf(np.log(a)) if a > 0 else 0)
    print(f"P(P_n in [{a}, {b}]): MC = {np.mean((P >= a) & (P <= b)):.4f}, "
          f"limit = {limit:.4f}")

x = np.linspace(0.01, 6, 500)
plt.hist(P, bins=120, range=(0, 6), density=True, alpha=0.6, label=f"P_n, n = {n}")
plt.plot(x, lognorm.pdf(x, s=1), "r-", lw=2, label="lognormal(0, 1)")
plt.legend(); plt.show()
