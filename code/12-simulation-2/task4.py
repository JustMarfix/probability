# Задача 4: f(x, y) = a(x^2 + y^2) на [20, 30]^2, a = 3/380000,
# acceptance-rejection с g1 = g2 = 1/10 на [20, 30], C = 27/19; 3D-гистограмма.
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(123)
a = 3 / 380000
C = 27 / 19
g = 1 / 10                          # g1 = g2 = 1/10 на [20, 30]
n = 10000

pts = []
tried = 0
while len(pts) < n:
    xs = np.random.uniform(20, 30, n)
    ys = np.random.uniform(20, 30, n)
    u = np.random.rand(n)
    tried += n
    acc = u * C * g * g <= a * (xs**2 + ys**2)
    pts.extend(zip(xs[acc], ys[acc]))
print("доля принятых:", len(pts) / tried)

pts = np.array(pts[:n])
X, Y = pts[:, 0], pts[:, 1]
print(X.mean(), Y.mean())

H, xe, ye = np.histogram2d(X, Y, bins=4, range=[[20, 30], [20, 30]])
xpos, ypos = np.meshgrid(xe[:-1], ye[:-1], indexing="ij")

ax = plt.figure().add_subplot(projection="3d")
ax.bar3d(xpos.ravel(), ypos.ravel(), 0, 2.5, 2.5, H.ravel(), shade=True)
ax.set_xlabel("x"); ax.set_ylabel("y")
plt.show()
