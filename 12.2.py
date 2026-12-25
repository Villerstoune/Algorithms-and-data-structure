def alphabeta(game):
    alpha, beta = float('-inf'), float('inf')
    visited = 0
    cuts = []
    for num, leaves in enumerate(game, 1):
        value = beta
        for pos, leaf in enumerate(leaves, 1):
            visited += 1
            value = min(value, leaf)
            if value <= alpha:
                cuts.append((num, pos, leaf, alpha, value))
                break
        alpha = max(alpha, value)
        print(f"Узел MIN{num}: оценка {value}, новая alpha = {alpha}")
    return alpha, visited, cuts

def minimax(game):
    return max(map(min, game))

game = [[4, 8, 6], [2, 9, 5], [7, 3, 8]]
print("Обход с альфа-бета отсечением:")
result, visited, cuts = alphabeta(game)
total = sum(map(len, game))
print(f"\nОценка корня (alpha-beta): {result}")
print(f"Отсечения (узел MIN, лист, значение, alpha, beta): {cuts}")
print(f"Просмотрено листьев: {visited} из {total}")
print(f"Оценка обычным минимаксом: {minimax(game)}")
print(f"Результаты равны: {result == minimax(game)}")
