# Задача 1: два прибора работают независимо с вероятностями 0.6 и 0.7.
# A -- оба работают; B -- хотя бы один; C -- ровно один.
import numpy as np

np.random.seed(123)
n = 100000

u = np.random.rand(n, 2)
works = u < np.array([0.6, 0.7])

a = works[:, 0] & works[:, 1]
b = works[:, 0] | works[:, 1]
c = works.sum(axis=1) == 1

print(a.mean(), b.mean(), c.mean())
