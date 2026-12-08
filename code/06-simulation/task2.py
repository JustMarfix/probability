# Задача 2: монетка (P(орёл) = 0.4) бросается 25 раз, +1000 за орла, -1000 за решку.
# Выигрыш <=> орлов K >= 13, K ~ Bin(25, 0.4).
from math import comb

import numpy as np

# Точно: сумма биномиальных вероятностей
terms = [comb(25, k) * 0.4 ** k * 0.6 ** (25 - k) for k in range(13, 26)]
print("точно:    ", sum(terms))

# Симуляция
np.random.seed(123)
n = 100000

heads = (np.random.rand(n, 25) < 0.4).sum(axis=1)
print("симуляция:", (heads >= 13).mean())
