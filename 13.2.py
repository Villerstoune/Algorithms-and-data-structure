from itertools import permutations, product

def pure_nash(game):
    rows, cols = range(len(game)), range(len(game[0]))
    return [
        (r, c) for r, c in product(rows, cols)
        if game[r][c][0] == max(game[k][c][0] for k in rows)
        and game[r][c][1] == max(game[r][k][1] for k in cols)
    ]

def dominates(first, second):
    return all(x >= y for x, y in zip(first, second))

def pareto_dominates(x, y):
    return dominates(x, y) and x != y

game = [
    [(3, 3), (0, 5)],
    [(5, 0), (1, 1)],
]
names = ["L", "R"]

found = [(names[r], names[c]) for r, c in pure_nash(game)]
print(f"Равновесия Нэша в чистых стратегиях: {found}")

pay_a = [[cell[0] for cell in row] for row in game]
pay_b = [[cell[1] for cell in col] for col in zip(*game)]
for player, pay in (("A", pay_a), ("B", pay_b)):
    print(f"\nДоминирующие стратегии игрока {player}:")
    for i, k in permutations(range(2), 2):
        if dominates(pay[i], pay[k]):
            print(f"  {names[i]} доминирует {names[k]}")

print("\nПосле исключения доминируемых стратегий:")
print(f"  (R, R) = {game[1][1]}")

print("\nПроверка на Парето-оптимальность:")
outcomes = {(names[r], names[c]): game[r][c] for r, c in product(range(2), range(2))}
for key, pay in outcomes.items():
    worse = any(pareto_dominates(other, pay) for other in outcomes.values())
    print(f"  {key} = {pay}: {'не оптимально по Парето' if worse else 'оптимально по Парето'}")
