from itertools import combinations
from math import factorial
import matplotlib.pyplot as plt

def coalitions(items, start=0):
    for size in range(start, len(items) + 1):
        yield from combinations(items, size)

def shapley(players, value):
    n = len(players)
    result = {}
    for player in players:
        others = [x for x in players if x != player]
        total = 0.0
        for group in coalitions(others):
            size = len(group)
            weight = factorial(size) * factorial(n - size - 1) / factorial(n)
            base = frozenset(group)
            total += weight * (value.get(base | {player}, 0) - value.get(base, 0))
        result[player] = total
    return result

players = ['A', 'B', 'C', 'D']
table = {
    '': 0,
    'A': 5, 'B': 3, 'C': 2, 'D': 1,
    'AB': 10, 'AC': 9, 'AD': 8, 'BC': 6, 'BD': 5, 'CD': 4,
    'ABC': 14, 'ABD': 13, 'ACD': 12, 'BCD': 11,
    'ABCD': 20,
}
value = {frozenset(key): val for key, val in table.items()}

phi = shapley(players, value)
print("Вектор Шепли:")
for player, share in phi.items():
    print(f"  игрок {player}: {share:.4f}")
print(f"Всего распределено: {sum(phi.values())}, v(ABCD) = {table['ABCD']}")

print("\nПринадлежность ядру (сумма долей >= v(S)):")
in_core = True
for group in coalitions(players, 1):
    got = sum(phi[x] for x in group)
    need = value[frozenset(group)]
    ok = got >= need - 1e-9
    in_core = in_core and ok
    print(f"  {list(group)}: доля={got:.4f}, v(S)={need}, {'выполнено' if ok else 'НАРУШЕНО'}")
print(f"Вектор лежит в ядре: {in_core}")

plt.bar(phi.keys(), phi.values(), color=['teal', 'orange', 'purple', 'gray'])
plt.title("Вектор Шепли по игрокам")
plt.xlabel("Игрок")
plt.ylabel("Доля выигрыша")
plt.show()
