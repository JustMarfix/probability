import numpy as np
from scipy.stats import binom, norm

n, p, k = 100, 0.5, 60
mu, sd = n * p, np.sqrt(n * p * (1 - p))

exact = binom.sf(k - 1, n, p)                 # P(S >= 60) = 1 - P(S <= 59)
clt0 = norm.sf((k - 0.0 - mu) / sd)           # alpha = 0
clt05 = norm.sf((k - 0.5 - mu) / sd)          # alpha = 1/2
print(f"exact      : {exact:.5f}")
print(f"CLT, a = 0 : {clt0:.5f}  (error {clt0 - exact:+.5f})")
print(f"CLT, a=1/2 : {clt05:.5f}  (error {clt05 - exact:+.5f})")
