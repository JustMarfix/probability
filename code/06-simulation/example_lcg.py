# Пример: линейный конгруэнтный генератор (LCG)
# x_{k+1} = (a x_k + c) mod m, u_k = x_k / m


def lcg(a, c, m, x0, n):
    x = x0
    out = []
    for _ in range(n):
        x = (a * x + c) % m
        out.append(x / m)
    return out


print(lcg(5, 3, 16, 7, 17))
