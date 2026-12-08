# Задача 1: f(x) = 1.25 - 0.25x на [2, 4], F^{-1}(u) = 5 - sqrt(9 - 8u).
# 10 000 реализаций методом обращения функции распределения.
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(123)


def sample_x(n):
    u = np.random.rand(n)
    return 5 - np.sqrt(9 - 8 * u)     # F^{-1}(u)


x = sample_x(10000)
print(x.min(), x.max(), x.mean())     # теоретическое среднее 17/6 ≈ 2.833

t = np.linspace(2, 4, 200)
plt.hist(x, bins=20, density=True, alpha=0.7)
plt.plot(t, 1.25 - 0.25 * t, 'r--')
plt.show()
