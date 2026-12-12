import numpy as np
from scipy.stats import poisson, norm

lam, k = 30, 25                                # P(X < 25) = P(X <= 24)
exact = poisson.cdf(k - 1, lam)
clt0 = norm.cdf((k - 1 - lam) / np.sqrt(lam))       # alpha = 0
clt05 = norm.cdf((k - 1 + 0.5 - lam) / np.sqrt(lam))  # alpha = 1/2
naive = norm.cdf((k - lam) / np.sqrt(lam))          # "X < 25" без поправки
print(f"exact               : {exact:.5f}")
print(f"CLT, a = 0 (<= 24)  : {clt0:.5f}  (error {clt0 - exact:+.5f})")
print(f"CLT, a = 0 (< 25)   : {naive:.5f}  (error {naive - exact:+.5f})")
print(f"CLT, a = 1/2 (24.5) : {clt05:.5f}  (error {clt05 - exact:+.5f})")
