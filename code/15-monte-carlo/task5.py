import numpy as np
import matplotlib.pyplot as plt


def monte_carlo(g_values, true=None, title=""):
    N = len(g_values)
    n = np.arange(1, N + 1)
    est = np.cumsum(g_values) / n
    var = np.full(N, np.nan)
    var[1:] = ((np.cumsum(g_values**2)[1:] - n[1:] * est[1:]**2)
               / (n[1:] - 1))
    se = np.sqrt(var / n)

    plt.figure(figsize=(12, 4))
    plt.plot(n, est, label="MC estimate")
    plt.fill_between(n, est - 2*se, est + 2*se, alpha=0.3,
                     label="± 2 SE")
    if true is not None:
        plt.axhline(true, color="red", linestyle="--",
                    label=f"True value ({true:.4f})")
    plt.xscale("log"); plt.xlabel("n"); plt.title(title)
    plt.legend()
    print(f"{title}: estimate = {est[-1]:.5f}, "
          f"SE = {se[-1]:.5f}")
    return est[-1], se[-1]


np.random.seed(123)
n = 100000
x, y = np.random.rand(n), np.random.rand(n)
r = np.sqrt(x**2 + y**2)
monte_carlo(np.exp(-r / 4) * (1 + np.sin(2 * r)), title="Double integral")

# Проверка детерминированной квадратурой (≈ 1.52575):
# from scipy import integrate
# g = lambda y, x: np.exp(-np.hypot(x, y) / 4) * (1 + np.sin(2 * np.hypot(x, y)))
# print(integrate.dblquad(g, 0, 1, 0, 1)[0])
plt.show()
