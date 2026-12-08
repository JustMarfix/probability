# Задача 3: надёжность электрической схемы, компоненты работают независимо
# с вероятностью 0.9. Последовательное соединение -- min, параллельное -- max.
import numpy as np

np.random.seed(123)
n = 100000

c = np.random.rand(n, 7) < 0.9

top = np.minimum(c[:, 2], c[:, 3])
bottom = np.minimum(c[:, 4], c[:, 5])

left = np.maximum(c[:, 0], c[:, 1])
middle = np.maximum(top, bottom)
system = np.minimum(left, np.minimum(middle, c[:, 6]))

print(system.mean())
