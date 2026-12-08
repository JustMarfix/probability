# Задача 2: X ~ Gamma(1.3, 5.6) методом acceptance-rejection,
# вспомогательное распределение Exp(4), C = 1.4.
import numpy as np
from scipy.special import gamma


def accept_reject(f, g_sample, g_pdf, C, n):
    """n реализаций из f; кандидаты из g; f <= C g"""
    out = []
    tried = 0                       # сколько кандидатов сгенерировали
    while len(out) < n:
        y = g_sample(n)             # сразу пачка из n кандидатов
        u = np.random.rand(n)
        tried += n
        out.extend(y[u * C * g_pdf(y) <= f(y)])
    print("доля принятых:", len(out) / tried)
    return np.array(out[:n])


np.random.seed(123)
alpha, lam = 1.3, 5.6
mu, C = 4.0, 1.4


def f(x):
    return lam**alpha * x**(alpha - 1) * np.exp(-lam * x) / gamma(alpha)


g = lambda y: mu * np.exp(-mu * y)
g_sample = lambda m: -np.log(np.random.rand(m)) / mu   # Exp(4)

x = accept_reject(f, g_sample, g, C, 10000)
print(x.mean(), x.var())   # теория: alpha/lam ≈ 0.2321, alpha/lam^2 ≈ 0.0415
