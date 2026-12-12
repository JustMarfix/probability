import numpy as np
from scipy.stats import norm

# n = 100 клиентов, mu = 3.2, sigma = 2.4; P(X_bar > 4)
n, mu, sigma = 100, 3.2, 2.4
z = (4 - mu) / (sigma / np.sqrt(n))
print(f"z = {z:.3f}, CLT: P(X_bar > 4) = {norm.sf(z):.5f}")
