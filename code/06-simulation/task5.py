# Задача 5: 500 случайных покупок SSD из Примера 3 (метод обращения функции
# распределения), столбчатая диаграмма.
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(123)

x = np.array([1, 2, 4, 8, 16])
p = np.array([0.05, 0.1, 0.35, 0.4, 0.1])
bounds = np.cumsum(p)

u = np.random.rand(500)
outcomes = x[np.searchsorted(bounds, u, side="right")]

# То же самое встроенным способом:
# outcomes = np.random.choice(x, size=500, p=p)

values, counts = np.unique(outcomes, return_counts=True)
print(values, counts)

plt.bar(range(len(values)), counts, tick_label=values)
plt.show()
