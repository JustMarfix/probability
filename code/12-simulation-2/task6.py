# Задача 6: 10 000 реализаций пары (X, Y) с заданной таблицей совместного
# распределения (дискретный метод обращения по пронумерованным парам).
import numpy as np

np.random.seed(123)
n = 10000

z = np.array([(1, 0), (1, 2), (1, 4), (2, 0), (2, 2), (2, 4)])
p = np.array([0.15, 0.15, 0.20, 0.05, 0.10, 0.35])
F = np.cumsum(p)

k = np.searchsorted(F, np.random.rand(n), side="right")
X, Y = z[k, 0], z[k, 1]

print(np.bincount(k, minlength=6) / n)
# То же встроенным способом: k = np.random.choice(6, size=n, p=p)
