import numpy as np
import matplotlib.pyplot as plt

np.random.seed(123)


def brownian(t=1.0, n=1000, paths=1):
    dt = t / n
    dW = np.random.normal(0, np.sqrt(dt), (paths, n))   # N(0, t/n)
    W = np.concatenate([np.zeros((paths, 1)), np.cumsum(dW, axis=1)], axis=1)
    return np.linspace(0, t, n + 1), W


time, W = brownian(paths=5)
plt.figure(figsize=(10, 5))
plt.plot(time, W.T, lw=0.8)
plt.plot(time, 2 * np.sqrt(time), "k--", time, -2 * np.sqrt(time), "k--")
plt.title("Brownian motion on [0, 1]"); plt.xlabel("t")
plt.show()

# Донскер: шкалированное блуждание Бернулли (n шагов на единицу времени,
# каждый шаг +-1/sqrt(n)) рядом с броуновским движением
for n in [10, 100, 10000]:
    steps = (2 * np.random.binomial(1, 0.5, n) - 1) / np.sqrt(n)
    plt.plot(np.linspace(0, 1, n + 1), np.concatenate([[0], np.cumsum(steps)]),
             lw=0.8, label=f"scaled Bernoulli walk, n = {n}")
time, W = brownian(n=10000)
plt.plot(time, W[0], "k", lw=0.8, label="Brownian motion")
plt.legend(); plt.xlabel("t")
plt.show()

# проверка свойств на 10000 траекториях
time, W = brownian(n=1000, paths=10000)
W03, W1 = W[:, 300], W[:, 1000]
print(f"D[W_1]          = {W1.var():.4f}  (теория 1)")
print(f"D[W_0.3]        = {W03.var():.4f}  (теория 0.3)")
print(f"cov(W_0.3, W_1) = {np.cov(W03, W1)[0, 1]:.4f}  (теория min(0.3, 1) = 0.3)")
print(f"corr(W_0.3, W_1 - W_0.3) = {np.corrcoef(W03, W1 - W03)[0, 1]:+.4f}  (теория 0)")
