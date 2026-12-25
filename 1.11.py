def nim_sum(piles):
    result = 0
    for pile in piles:
        result ^= pile
    return result

def winning_moves(piles):
    s = nim_sum(piles)
    if not s:
        return []
    return [(idx, p - (p ^ s), p ^ s) for idx, p in enumerate(piles) if (p ^ s) < p]

def apply_move(piles, idx, left):
    result = list(piles)
    result[idx] = left
    return result

piles = [1, 3, 5]
s = nim_sum(piles)
print(f"Исходная позиция: {piles}")
print(f"Ним-сумма = {s} -> позиция {'выигрышная' if s else 'проигрышная'}")
moves = winning_moves(piles)
print("Список выигрышных ходов:")
for idx, take, left in moves:
    after = apply_move(piles, idx, left)
    print(f"  кучка {idx+1}: взять {take} ({piles[idx]} -> {left}), получим {after}, XOR={nim_sum(after)}")
if moves:
    idx, take, left = moves[0]
    print(f"\nРекомендуемый ход: кучка {idx+1}, взять {take} -> {apply_move(piles, idx, left)}")
