# Задача 5: f(x, y) = x e^{-x(1+y)}, x, y >= 0.
# X ~ Exp(1), Y | X = x ~ Exp(x) -- метод обращения: сначала X, затем Y при X = x.
import numpy as np

np.random.seed(123)
n = 10000

x = -np.log(1 - np.random.rand(n))           # X ~ Exp(1)
y = -np.log(1 - np.random.rand(n)) / x       # Y | X = x ~ Exp(x)

print(x.mean(), (y <= 1).mean(), (y > 5).mean())
