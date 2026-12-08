# Пример: вихрь Мерсенна (генератор NumPy по умолчанию для np.random.*)
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(123)
x = np.random.rand(500)

plt.plot(x, '.')
plt.show()
