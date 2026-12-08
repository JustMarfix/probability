# Задача 4: multiple-choice-тест из 40 вопросов (10 по 2 варианта, 13 по 3,
# 13 по 4, 4 по 5), ответы наугад. P(не менее 20 верных ответов).
import numpy as np

# Точно: распределение числа верных ответов -- свёртка бернуллиевских
poly = np.array([1.0])
for k, m in ((2, 10), (3, 13), (4, 13), (5, 4)):
    for _ in range(m):
        poly = np.convolve(poly, [1 - 1 / k, 1 / k])

print("точно:    ", poly[20:].sum())

# Симуляция
np.random.seed(123)
n = 100000

options = np.repeat([2, 3, 4, 5], [10, 13, 13, 4])
correct = (np.random.rand(n, 40) < 1 / options).sum(axis=1)

print("симуляция:", (correct >= 20).mean(), "среднее:", correct.mean())
