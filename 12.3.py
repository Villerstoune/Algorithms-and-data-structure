def minimax(tree, is_max):
    if not isinstance(tree, list):
        return tree
    values = [minimax(child, not is_max) for child in tree]
    return max(values) if is_max else min(values)

game = [[1, 0, 0], [-1, 1], [0, -1], [0, 1]]
root = minimax(game, True)
o_values = [minimax(branch, False) for branch in game]
best = [n for n, val in enumerate(o_values, 1) if val == root]

print(f"Оценки узлов MIN (ход O): {o_values}")
print(f"Оценка корня (ход X): {root}")
print(f"Лучшие ходы X (поддеревья): {best}")
print(f"\nПри верной игре: X выбирает поддерево {best[0]}, "
      f"O отвечает листом с оценкой {root}, итог {root} (ничья)")
