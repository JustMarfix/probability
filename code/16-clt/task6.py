import numpy as np
from scipy.stats import norm, binom

# P(S = 70), S ~ Bin(243, 0.25): локальная теорема Муавра--Лапласа
n, p, k = 243, 0.25, 70
sd = np.sqrt(n * p * (1 - p))
x = (k - n * p) / sd
print(f"np = {n * p}, sd = {sd}, x = {x:.4f}")
print(f"local MLT : {norm.pdf(x) / sd:.5f}")
print(f"exact     : {binom.pmf(k, n, p):.5f}")
