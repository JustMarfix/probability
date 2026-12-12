import numpy as np
from scipy.stats import chi2, norm

# Z_n ~ chi2_n: (Z_n - n)/sqrt(2n) -> N(0, 1), т.е. (Z_n - n)/sqrt(n) -> N(0, 2)
for n in [10, 100, 1000, 10000]:
    print(f"n = {n:5d}: P((Z-n)/sqrt(n) <= 1) = {chi2.cdf(n + np.sqrt(n), n):.4f}, "
          f"P((Z-n)/sqrt(2n) <= 1) = {chi2.cdf(n + np.sqrt(2 * n), n):.4f}")
print(f"Phi(1/sqrt(2)) = {norm.cdf(1 / np.sqrt(2)):.4f}, Phi(1) = {norm.cdf(1):.4f}")

np.random.seed(123)
n = 1000
Z = np.random.chisquare(n, 100000)
W = (Z - n) / np.sqrt(n)
print(f"MC, n = {n}: D[(Z-n)/sqrt(n)] = {W.var():.4f} (теория 2)")
