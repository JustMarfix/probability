import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import cauchy, norm

np.random.seed(123)
N, n = 10000, 1000
X = cauchy.rvs(size=(N, n))               # gamma = 1
S = X.sum(axis=1)                          # N реализаций S_n
means = S / n                              # средние: снова Cauchy(1)

print("квантили S_n/n (5%, 25%, 50%, 75%, 95%):",
      np.round(np.quantile(means, [.05, .25, .5, .75, .95]), 3))
print("квантили Cauchy(1):                     ",
      np.round(cauchy.ppf([.05, .25, .5, .75, .95]), 3))
print("P(|S_n/n| > 10):", np.mean(np.abs(means) > 10),
      " теория:", 2 * cauchy.sf(10))
print("min, max S_n:", S.min(), S.max())

x = np.linspace(-10, 10, 500)
plt.hist(means, bins=100, range=(-10, 10), density=True, alpha=0.6,
         color="steelblue", edgecolor="black", label="S_n / n")
plt.plot(x, cauchy.pdf(x), "r-", lw=2, label="Cauchy(1)")
plt.plot(x, norm.pdf(x), "g--", lw=2, label="N(0, 1)")
plt.legend(); plt.title(f"Cauchy: S_n / n, n = {n}, N = {N}")
plt.show()

# траектория среднего одной последовательности -- ЗБЧ тоже не работает
plt.figure()
plt.plot(np.cumsum(X[0]) / np.arange(1, n + 1))
plt.xlabel("n"); plt.title("running mean of Cauchy(1)")
plt.show()
