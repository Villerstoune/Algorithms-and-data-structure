def pure_nash(game):
    rows, cols = range(len(game)), range(len(game[0]))
    return [
        (r, c) for r in rows for c in cols
        if game[r][c][0] == max(game[k][c][0] for k in rows)
        and game[r][c][1] == max(game[r][k][1] for k in cols)
    ]

def mixed_nash_2x2(A):
    (a, b), (c, d) = A
    den_q = (b - d) + (c - a)
    den_p = (d - c) + (a - b)
    if den_q == 0 or den_p == 0:
        return None
    q = (b - d) / den_q
    p = (d - c) / den_p
    if not (0 < p < 1 and 0 < q < 1):
        return None
    return (p, 1 - p), (q, 1 - q)

def dominates(first, second):
    return all(x >= y for x, y in zip(first, second))

game = [
    [(4, 3), (1, 4)],
    [(3, 1), (2, 2)],
]
A = [[4, 1], [3, 2]]

print(f"Равновесия Нэша в чистых стратегиях: {pure_nash(game)}")
print(f"Равновесие в смешанных стратегиях: {mixed_nash_2x2(A)}")

a1, a2 = [[cell[0] for cell in row] for row in game]
b1, b2 = [[cell[1] for cell in col] for col in zip(*game)]
print(f"Стратегия A1 доминирует A2 (игрок 1)? {dominates(a1, a2)}")
print(f"Стратегия B2 доминирует B1 (игрок 2)? {dominates(b2, b1)}")
