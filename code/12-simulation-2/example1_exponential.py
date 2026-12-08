# Пример 1: Exp(lambda) методом обращения функции распределения,
# сравнение со встроенным генератором NumPy.
import numpy as np
import matplotlib.pyplot as plt


def generate_exponential_inverse_transform(lambda_rate, size=1):
    u = np.random.uniform(0, 1, size=size)
    x = -(1 / lambda_rate) * np.log(1 - u)     # x = F^{-1}(u)
    return x


np.random.seed(123)
lambda_val = 0.5
N_samples = 10000

generated_samples = generate_exponential_inverse_transform(lambda_val, size=N_samples)
numpy_samples = np.random.exponential(scale=1/lambda_val, size=N_samples)  # scale = 1/lambda

t = np.linspace(0, 15, 300)
fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
for ax, s, name in [(axes[0], generated_samples, "Inverse transform"),
                    (axes[1], numpy_samples, "np.random.exponential")]:
    ax.hist(s, bins=50, density=True, alpha=0.7, label=name)
    ax.plot(t, lambda_val * np.exp(-lambda_val * t), 'r--', label='PDF')
    ax.legend()
plt.show()
