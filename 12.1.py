def solve_minimax(game):
    lows = [min(node) for node in game]
    best = max(lows)
    return lows, best, lows.index(best) + 1

game = [[7, 2, 1], [9, 4, 6], [3, 8, 1]]
lows, best, move = solve_minimax(game)
print(f"Оценки узлов MIN: {lows}")
print(f"Оценка корня: {best}")
print(f"Лучший ход MAX: поддерево {move}")
print(f"Контрольный расчёт: {max(map(min, game))}")
