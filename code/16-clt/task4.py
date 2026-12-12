import numpy as np
from scipy.stats import norm, skellam

# P(2 S_300 > S_600 - 30) = P(A - B > -30), A, B ~ Pois(300) независимы
clt = norm.cdf(30 / np.sqrt(600))
clt_corr = norm.cdf(29.5 / np.sqrt(600))       # D целое: D > -30 <=> D >= -29
exact = skellam.sf(-30, 300, 300)               # A - B ~ Skellam(300, 300)
print(f"CLT          : {clt:.4f}")
print(f"CLT, a = 1/2 : {clt_corr:.4f}")
print(f"exact        : {exact:.4f}")

np.random.seed(123)
X = np.random.poisson(1, (100000, 600))
S300, S600 = X[:, :300].sum(axis=1), X.sum(axis=1)
print(f"MC           : {np.mean(2 * S300 > S600 - 30):.4f}")
