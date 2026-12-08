# Задача 3: f(x) = (4 - x^2)/9 на [-1, 2] методом acceptance-rejection,
# g -- плотность Uniform[-1, 2], C = 4/3.
import numpy as np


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

f = lambda x: (4 - x**2) / 9 * ((-1 <= x) & (x <= 2))
g = lambda y: np.full_like(y, 1/3)
g_sample = lambda m: np.random.uniform(-1, 2, m)

x = accept_reject(f, g_sample, g, 4/3, 10000)
print(x.mean())
