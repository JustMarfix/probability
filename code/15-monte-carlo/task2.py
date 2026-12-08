import numpy as np
import matplotlib.pyplot as plt

# np.random.seed(123)
N = 5000
x = np.random.normal(0, 1, N)
n = np.arange(1, N + 1)

mean = np.cumsum(x) / n
var = np.full(N, np.nan)
var[1:] = ((np.cumsum(x**2)[1:] - n[1:] * mean[1:]**2)
           / (n[1:] - 1))
sd = np.sqrt(var)

plots = [(mean, 0, 'Sample mean'), (var, 1, 'Sample variance'),
         (sd, 1, 'Sample std')]
for y, true, name in plots:
    plt.figure(figsize=(12, 4))
    plt.plot(n, y, label=name)
    plt.axhline(true, color='red', linestyle='--',
                label=f'True value ({true})')
    plt.xscale('log'); plt.xlabel('n'); plt.legend()
plt.show()

print(mean[-1], var[-1], sd[-1])
