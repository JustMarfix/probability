# Задача 6: цены SSD из Примера 3 -- 100, 150, 200, 250, 300 евро.
# Выручка от 80 покупок, P(выручка >= 15000).
import numpy as np
import matplotlib.pyplot as plt

# Симуляция
np.random.seed(123)
n = 100000

y = np.array([100, 150, 200, 250, 300])
p = np.array([0.05, 0.1, 0.35, 0.4, 0.1])

revenue = np.random.choice(y, size=(n, 80), p=p).sum(axis=1)
print("симуляция:", (revenue >= 15000).mean(), "min:", revenue.min())

# Точно: цены в единицах по 50 (2, ..., 6), свёртка 80 копий распределения
step = np.zeros(7)
step[2:] = [0.05, 0.1, 0.35, 0.4, 0.1]

poly = np.array([1.0])
for _ in range(80):
    poly = np.convolve(poly, step)

print("точно:    ", poly[300:].sum())   # 15000 / 50 = 300

plt.hist(revenue, bins=np.arange(16000, 19401, 100))
plt.show()
