import matplotlib.pyplot as plt
import numpy as np

TOTAL = 8

def nash_solution(total, threat):
    surplus = total - sum(threat)
    return tuple(t + surplus / 2 for t in threat)

base = (1, 1)
for point in [base, (2, 2), (3, 1)]:
    first, second = nash_solution(TOTAL, point)
    print(f"Точка разногласия {point}: u1={first}, u2={second}, в сумме {first + second}")

# Построение графика для базового случая
best = nash_solution(TOTAL, base)
xs = np.linspace(1, 7, 100)

plt.figure(figsize=(7, 5))
plt.fill_between([0, TOTAL], 0, TOTAL, alpha=0.1)
plt.plot(xs, TOTAL - xs, color='purple', label='Парето-граница')
plt.scatter(*base, color='red', zorder=5, label=f'Разногласие {base}')
plt.scatter(*best, color='green', zorder=5, label=f'Решение Нэша {best}')
plt.xlabel('Полезность игрока 1')
plt.ylabel('Полезность игрока 2')
plt.title('Решение Нэша в задаче торга')
plt.legend()
plt.grid(True)
plt.show()
