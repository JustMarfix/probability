#import "../../utils/core.typ": *
#import "../../packages/cetz.typ": cetz, plot

// Значения n, в которых сняты точки траекторий (ось n логарифмическая).
#let mc-n = (1, 2, 3, 5, 7, 10, 15, 20, 30, 40, 50, 70, 100, 150, 200, 300, 400, 500, 700,
  1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000)

// Траектория running-оценки при росте n + горизонтальная линия истинного значения.
#let mc-path(values, truth, y-min, y-max, y-step, ns: mc-n, size: (9, 3.2)) = {
  let line-col = if config.monochrome { black } else { blue }
  let hot = if config.monochrome { black } else { red }
  let pts = ns.zip(values).filter(((n, v)) => v != none)

  cetz.canvas({
    plot.plot(
      size: size,
      axis-style: "left",
      x-label: $n$, y-label: none,
      x-mode: "log",
      x-min: 1, x-max: 5000,
      y-min: y-min, y-max: y-max,
      x-tick-step: 1, y-tick-step: y-step,
      x-format: v => text(size: 0.7em)[#calc.round(v)],
      y-format: v => text(size: 0.7em)[#calc.round(v, digits: 2)],
      {
        plot.add(((1, truth), (5000, truth)), style: (stroke: (paint: hot, thickness: 0.9pt, dash: "dashed")))
        plot.add(pts, style: (stroke: (paint: line-col, thickness: 1pt)))
      },
    )
  })
}

== Задачи

Тема семинара -- закон больших чисел и его главное практическое применение: приближённое вычисление мат. ожиданий и интегралов методом Монте-Карло.

#th(name: "усиленный ЗБЧ")[
  Пусть $(X_n)_(n in NN)$ -- независимые одинаково распределённые СВ с конечным мат. ожиданием $mu := EE[X_1]$. Тогда
  $ overline(X)_n := 1/n sum_(i = 1)^n X_i -->_(n -> oo) mu quad PP"-п.н." $
]

#example(name: "1, игральная кость")[
  Бросок честной кости -- это СВ $X_1$, равномерно распределённая на ${1, dots, 6}$, $EE[X_1] = (1 + dots + 6)\/6 = 3.5$. Повторяя бросок, получаем н.о.р. $(X_n)_(n in NN)$, и по УЗБЧ $overline(X)_n -> 3.5$ п.н. Файл `Example1-Seminar7-Module2.py` симулирует $5000$ бросков (`np.random.randint(1, 7, size=5000)`), считает running average как `np.cumsum(rolls) / np.arange(1, 5001)` и рисует его вместе с линией $y = 3.5$: уже после $~1000$ бросков среднее почти не отличается от $3.5$.
]

=== Закон больших чисел

#task(name: "1")[
  + Найдите дисперсию СВ $X_1$ из Примера 1. При вычислении воспользуйтесь формулой суммы квадратов первых $n$ натуральных чисел: $1^2 + 2^2 + dots + n^2 = (n(n + 1)(2n + 1))/6$.
  + С помощью неравенства Чебышёва оцените вероятность того, что при $n = 1000$ среднее арифметическое симуляций бросков игральной кости в Примере 1 отклонится от истинного значения $mu$ не менее, чем на $0.1$.
]

#solve[
  + Второй момент по формуле суммы квадратов при $n = 6$:
    $ EE[X_1^2] = 1/6 (1^2 + dots + 6^2) = 1/6 dot (6 dot 7 dot 13)/6 = 91/6. $
    Тогда
    $ DD[X_1] = EE[X_1^2] - (EE[X_1])^2 = 91/6 - 49/4 = (182 - 147)/12 = boxed(35/12 approx 2.917). $
  + Броски независимы, поэтому $EE[overline(X)_n] = mu = 3.5$ и $DD[overline(X)_n] = DD[X_1]\/n$. По неравенству Чебышёва $PP(abs(Y - EE[Y]) >= epsilon) <= DD[Y]\/epsilon^2$ с $Y = overline(X)_1000$, $epsilon = 0.1$:
    $ PP(abs(overline(X)_1000 - 3.5) >= 0.1) <= (35\/12)/(1000 dot 0.1^2) = 35/120 = boxed(7/24 approx 0.292). $
]

#task(name: "2")[
  + На основе кода программы файла `Example1-Seminar7-Module2.py` напишите программу, симулирующую $5000$ независимых случайных величин со стандартным нормальным распределением $cal(N)(0, 1)$ (можно воспользоваться, например, `np.random.normal(mu, sigma, n)`). Визуализируйте поведение арифметического среднего при возрастании $n$ в сравнении с истинным мат. ожиданием.
  + На основе симуляций пункта (i) вычислите при каждом $n$ от $1$ до $5000$ значение выборочной дисперсии (sample variance) (сравните с Задачей 4 Семинара 6)
    $ Sigma_n^2 := 1/(n - 1) sum_(j = 1)^n (X_j - overline(X)_n)^2, quad "где" quad overline(X)_n := 1/n sum_(j = 1)^n X_j. $
    Визуализируйте поведение выборочной дисперсии при возрастании $n$ и сравните с истинным значением дисперсии симулируемого распределения.
  + Рассмотрим выборочное стандартное отклонение (sample standard deviation) $s_n := sqrt(Sigma_n^2)$. Каково поведение $s_n$ при $n$, стремящемся к бесконечности?
]

#solve[
  Здесь $mu = 0$, $sigma^2 = 1$.

  Чтобы не считать $Sigma_n^2$ заново для каждого $n$ за $O(n)$, используем формулу $(*)$ из задачи 4 предыдущего семинара:
  $ sum_(j = 1)^n (X_j - overline(X)_n)^2 = sum_(j = 1)^n X_j^2 - n overline(X)_n^2 quad ==> quad Sigma_n^2 = (S_n^((2)) - n overline(X)_n^2)/(n - 1), $
  где $S_n^((2)) := sum_(j <= n) X_j^2$ -- накопленная сумма квадратов. Тогда всё считается двумя `np.cumsum`.

  ```python
  import numpy as np
  import matplotlib.pyplot as plt

  np.random.seed(123)
  N = 5000
  x = np.random.normal(0, 1, N)
  n = np.arange(1, N + 1)

  mean = np.cumsum(x) / n                   # (i)  X̄_n
  var = np.full(N, np.nan)                  # (ii) Σ²_n (n = 1 -- nan)
  var[1:] = ((np.cumsum(x**2)[1:] - n[1:] * mean[1:]**2)
             / (n[1:] - 1))
  sd = np.sqrt(var)                         # (iii) s_n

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
  ```
  Программа выводит $overline(X)_5000 approx 0.0211$, $Sigma_5000^2 approx 0.9759$, $s_5000 approx 0.9879$.

  + Траектория $overline(X)_n$ (пунктир -- $mu = 0$).
    #align(center, mc-path(
      (-1.0856, -0.0441, 0.0649, -0.378, -0.3808, -0.2695, -0.204, 0.1144, 0.0447, -0.0834,
       0.0133, 0.0805, 0.0271, 0.0578, 0.0038, -0.0292, -0.0553, -0.0386, -0.0072, -0.0396,
       -0.0065, -0.0156, -0.0035, -0.0069, 0.0032, 0.0114, 0.0179, 0.0211),
      0, -1.2, 0.4, 0.4,
    ))
  
  + Траектория $Sigma_n^2$ (пунктир -- $sigma^2 = 1$):
    #align(center, mc-path(
      (none, 2.1694, 1.1204, 1.0356, 2.0764, 1.6983, 1.3347, 1.5812, 1.4094, 1.3949,
       1.4441, 1.3395, 1.2858, 1.1968, 1.1131, 1.0573, 0.9883, 1.0084, 0.9932, 1.0026,
       0.9497, 0.9607, 0.9565, 0.9617, 0.9601, 0.9669, 0.9725, 0.9759),
      1, 0, 2.4, 0.4,
    ))
  + Функция $t |-> sqrt(t)$ непрерывна на $[0, oo)$. Поэтому для каждого $omega$, при котором $Sigma_n^2 (omega) -> sigma^2$ (а это множество вероятности $1$), верно и $sqrt(Sigma_n^2 (omega)) -> sqrt(sigma^2)$. Итак,
    $ boxed(s_n -> sigma = 1 quad PP"-п.н.") $
]

=== Интегрирование методом Монте-Карло

Чтобы приближённо вычислить $EE[g(X)]$:
+ генерируем н.о.р. $X_1, dots, X_n$ с тем же распределением, что и $X$;
+ вычисляем $g(X_1), dots, g(X_n)$;
+ по УЗБЧ (применённому к н.о.р. СВ $g(X_i)$, если $EE[abs(g(X))] < oo$)
  $ EE[g(X)] approx hat(I)_n := 1/n sum_(i = 1)^n g(X_i). $

Точность контролируем стандартной ошибкой $"SE"_n := s_n\/sqrt(n)$, где $s_n$ -- выборочное стандартное отклонение значений $g(X_1), dots, g(X_n)$. Так как $"SE"_n approx sigma_g \/ sqrt(n)$, для точности $delta$ нужно $n approx (sigma_g\/delta)^2$.

Чтобы посчитать интеграл $integral_a^b g(x) dif x$, берём $X sim "Uniform"[a, b]$ с плотностью $1/(b - a) bb(1)_([a, b])$:
$ integral_a^b g(x) dif x = (b - a) integral_a^b g(x) f_X (x) dif x = (b - a) EE[g(X)]. $

#example(name: "2")[
  $EE[e^X]$, $X sim cal(N)(0, 1)$ -- это ПФМ в точке $1$: $M_X (1) = e^(1\/2) approx 1.6487$. Файл `Example2-Seminar7-Module2.py` генерирует $100 thin 000$ реализаций `np.random.normal(0, 1, n)`, берёт `np.mean(np.exp(X))` и получает то же число с точностью до $~0.01$.
]

Все три задачи ниже решаются одной и той же функцией:

```python
import numpy as np
import matplotlib.pyplot as plt

def monte_carlo(g_values, true=None, title=''):
    """g_values -- массив g(X_1), ..., g(X_n)."""
    N = len(g_values)
    n = np.arange(1, N + 1)
    est = np.cumsum(g_values) / n           # Î_n при каждом n
    var = np.full(N, np.nan)                # s_n^2
    var[1:] = ((np.cumsum(g_values**2)[1:] - n[1:] * est[1:]**2)
               / (n[1:] - 1))
    se = np.sqrt(var / n)                   # SE_n = s_n / sqrt(n)

    plt.figure(figsize=(12, 4))
    plt.plot(n, est, label='MC estimate')
    plt.fill_between(n, est - 2*se, est + 2*se, alpha=0.3,
                     label='± 2 SE')
    if true is not None:
        plt.axhline(true, color='red', linestyle='--',
                    label=f'True value ({true:.4f})')
    plt.xscale('log'); plt.xlabel('n'); plt.title(title)
    plt.legend()
    print(f'{title}: estimate = {est[-1]:.5f}, '
          f'SE = {se[-1]:.5f}')
    return est[-1], se[-1]
```

#task(name: "3")[
  С помощью метода Монте-Карло вычислите приближённо $EE[cos(X)]$, где $X sim cal(N)(0, 1)$.

  _По желанию_: визуализируйте поведение построенного приближения при возрастании $n$; вычислите для каждого $n$ приближённое значение стандартной ошибки $s_n\/sqrt(n)$ среднего $1/n sum_(i = 1)^n g(X_i)$ для контроля точности приближения; выберите $n$ в соответствии с желаемой точностью.
]

#solve[
  Посчитаем точное значение для проверки. $cos x = (e^(i x) + e^(-i x))\/2$, а для $X sim cal(N)(0, 1)$ характеристическая функция $EE[e^(i t X)] = e^(-t^2\/2)$ (это $M_X (i t)$). Поэтому
  $ EE[cos X] = (e^(-1\/2) + e^(-1\/2))/2 = e^(-1\/2) approx 0.60653. $
  Заодно найдём дисперсию $g(X) = cos X$: $cos^2 X = (1 + cos 2X)\/2$ и $EE[cos 2X] = e^(-2)$, так что
  $ sigma_g^2 = DD[cos X] = (1 + e^(-2))/2 - e^(-1) approx 0.1998, quad sigma_g approx 0.447. $

  *Монте-Карло.*
  ```python
  np.random.seed(123)
  x = np.random.normal(0, 1, 100000)
  monte_carlo(np.cos(x), true=np.exp(-0.5), title='E[cos X]')
  ```
  Результат: $hat(I)_n approx 0.60630$ при $n = 10^5$, $"SE" approx 0.0014$ ($s_n approx 0.4458$ -- близко к $sigma_g$). Истинное $0.60653$ отличается на $0.0002$, т.е. на $0.2$ стандартной ошибки:
  $ boxed(EE[cos X] approx 0.606 plus.minus 0.003) quad (plus.minus 2 "SE"). $
  Первые $5000$ шагов траектории (пунктир -- $e^(-1\/2)$); при $n = 5000$ имеем $hat(I)_n approx 0.6126$, $"SE" approx 0.0062$:
  #align(center, mc-path(
    (0.4664, 0.5044, 0.6564, 0.5742, 0.2907, 0.3892, 0.4967, 0.4325, 0.4654, 0.4877,
     0.4775, 0.4919, 0.5013, 0.5335, 0.5754, 0.59, 0.6097, 0.6018, 0.6053, 0.6049,
     0.622, 0.6196, 0.621, 0.6183, 0.6189, 0.617, 0.6142, 0.6126),
    calc.exp(-0.5), 0.2, 0.8, 0.2,
  ))

  *Выбор $n$.* Чтобы $2 "SE" <= delta$, нужно $n >= (2 sigma_g\/delta)^2 approx 0.8\/delta^2$: для $delta = 0.01$ хватит $n approx 8000$, для $delta = 0.001$ -- уже $n approx 8 dot 10^5$.
]

#task(name: "4")[
  + С помощью равномерного распределения на отрезке $[0, pi]$ вычислите методом Монте-Карло интеграл
    $ 1/pi integral_0^pi sin(x) dif x. $
    Вычислите этот интеграл аналитически и сравните результаты. _По желанию_: визуализация и стандартная ошибка, как в задаче 3.
  + Как с помощью построенных симуляций аппроксимировать число $pi$?
]

#solve[
  + *Аналитически:*
    $ 1/pi integral_0^pi sin x dif x = 1/pi [-cos x]_0^pi = 1/pi (1 + 1) = 2/pi approx 0.63662. $
    *Сведение к мат. ожиданию.* Пусть $U sim "Uniform"[0, pi]$, $f_U = 1/pi bb(1)_([0, pi])$. Тогда
    $ 1/pi integral_0^pi sin x dif x = integral_0^pi sin x dot f_U (x) dif x = EE[sin U] $
    (множитель $b - a = pi$ сократился с $1\/pi$). Дисперсия: $EE[sin^2 U] = 1/pi integral_0^pi sin^2 x dif x = 1/2$, так что $sigma_g^2 = 1/2 - 4/pi^2 approx 0.0947$, $sigma_g approx 0.308$.
    ```python
    np.random.seed(123)
    u = np.random.uniform(0, np.pi, 100000)
    est, se = monte_carlo(np.sin(u), true=2/np.pi, title='(1/pi) int sin')
    ```
    Результат: $hat(I)_n approx 0.63733$, $"SE" approx 0.00097$ (при $n = 10^5$); отличие от $2\/pi approx 0.63662$ -- $0.0007$, т.е. $< 1 "SE"$:
    $ boxed(1/pi integral_0^pi sin x dif x approx 0.637 plus.minus 0.002 quad "vs" quad 2/pi approx 0.6366.) $
    Траектория на первых $5000$ шагах (пунктир -- $2\/pi$):
    #align(center, mc-path(
      (0.8155, 0.7991, 0.7507, 0.8021, 0.7203, 0.7819, 0.7713, 0.768, 0.7774, 0.771,
       0.7604, 0.757, 0.7333, 0.7063, 0.6894, 0.6534, 0.6561, 0.6437, 0.6441, 0.6465,
       0.6277, 0.6273, 0.6285, 0.6309, 0.6322, 0.6331, 0.6316, 0.6328),
      2 / calc.pi, 0.55, 0.85, 0.1,
    ))
    Для $2 "SE" <= delta$ нужно $n >= (2 dot 0.308\/delta)^2 approx 0.38\/delta^2$.
  + Так как $EE[sin U] = 2\/pi$, имеем $pi = 2\/EE[sin U]$. По УЗБЧ $hat(I)_n -> 2\/pi$ п.н., функция $t |-> 2\/t$ непрерывна в точке $2\/pi != 0$, поэтому
    $ boxed(hat(pi)_n := 2/hat(I)_n = (2n)/(sum_(i = 1)^n sin U_i) --> pi quad PP"-п.н.") $
    ```python
    print(2 / est)        # 3.13807
    ```
    При $n = 10^5$ получаем $hat(pi)_n approx 3.1381$ (ошибка $0.0035$). Погрешность $hat(pi)_n$ по дельта-методу $approx |(2\/t)'| dot "SE" = 2\/hat(I)_n^2 dot "SE" approx 4.9 dot 0.00097 approx 0.005$ -- согласуется.
]

#task(name: "5")[
  С помощью равномерного распределения на квадрате $[0, 1] times [0, 1]$ вычислите методом Монте-Карло интеграл
  $ integral_0^1 integral_0^1 e^(-1/4 sqrt(x^2 + y^2)) (1 + sin(2 sqrt(x^2 + y^2))) dif x dif y. $
  _По желанию_: визуализация и стандартная ошибка, как в задаче 3.
]

#solve[
  Пусть $(X, Y) sim "Uniform"([0, 1]^2)$, т.е. $X, Y$ независимы и $"Uniform"[0, 1]$; совместная плотность $f_(X, Y) = bb(1)_([0, 1]^2)$, площадь квадрата равна $1$. Положим $g(x, y) := e^(-r\/4) (1 + sin 2r)$, $r = sqrt(x^2 + y^2)$. Тогда
  $ I = integral.double_([0, 1]^2) g(x, y) f_(X, Y) (x, y) dif x dif y = EE[g(X, Y)], $
  и $g$ ограничена ($0 <= g <= 2$), так что УЗБЧ применим к н.о.р. $g(X_i, Y_i)$.
  ```python
  np.random.seed(123)
  n = 100000
  x, y = np.random.rand(n), np.random.rand(n)
  r = np.sqrt(x**2 + y**2)
  monte_carlo(np.exp(-r / 4) * (1 + np.sin(2 * r)), title='Double integral')
  ```
  Результат при $n = 10^5$: $hat(I)_n approx 1.52490$, $"SE" approx 0.00047$ ($s_n approx 0.149$), т.е.
  $ boxed(I approx 1.525 plus.minus 0.001) quad (plus.minus 2 "SE"). $
  Для проверки -- детерминированная квадратура `scipy.integrate.dblquad` даёт $I approx 1.52575$; отличие $0.00085 approx 1.8 "SE"$, в пределах ожидаемого разброса.

  Траектория на первых $5000$ шагах (пунктир -- значение квадратуры):
  #align(center, mc-path(
    (1.6619, 1.6122, 1.5308, 1.5677, 1.5724, 1.5548, 1.555, 1.5535, 1.5522, 1.5611,
     1.561, 1.5514, 1.5469, 1.5347, 1.5283, 1.528, 1.5289, 1.5297, 1.5257, 1.5321,
     1.5251, 1.5252, 1.5247, 1.5251, 1.5242, 1.5235, 1.5238, 1.524),
    1.52575, 1.45, 1.7, 0.05,
  ))
  Для $2 "SE" <= delta$ нужно $n >= (2 dot 0.149\/delta)^2 approx 0.089\/delta^2$: для третьего знака ($delta = 0.001$) -- около $9 dot 10^4$ точек.
]
