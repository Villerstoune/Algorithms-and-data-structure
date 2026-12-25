def nim_sum(piles):
    result = 0
    for pile in piles:
        result ^= pile
    return result

def choose_move(piles):
    s = nim_sum(piles)
    for idx, p in enumerate(piles):
        if (p ^ s) < p:
            return idx, p - (p ^ s)
    # выигрышного хода нет: берём один предмет из первой непустой кучки
    for idx, p in enumerate(piles):
        if p > 0:
            return idx, 1
    return None

piles = [2, 3, 4, 5]
s = nim_sum(piles)
print(f"Исходная позиция: {piles}")
print(f"Ним-сумма = {s} -> позиция {'выигрышная' if s else 'проигрышная'}")

print("\nПеребор ходов первого игрока:")
for idx, p in enumerate(piles):
    for take in range(1, p + 1):
        after = piles.copy()
        after[idx] -= take
        rest = nim_sum(after)
        status = "выигрышная" if rest else "проигрышная"
        print(f"  кучка {idx+1}, взять {take} -> {after}, XOR={rest}, {status} для 2-го")

print("\nИгра компьютера с компьютером:")
state = piles.copy()
player = 1
while sum(state) > 0:
    idx, take = choose_move(state)
    state[idx] -= take
    print(f"  Игрок {player}: кучка {idx+1}, взял {take} -> {state}")
    last = player
    player = 2 if player == 1 else 1
print(f"Победил игрок {last}")
