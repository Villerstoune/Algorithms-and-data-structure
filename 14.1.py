def ranking(bids):
    return sorted(bids.items(), key=lambda item: item[1], reverse=True)

def vickrey(bids):
    (winner, top), (_, second) = ranking(bids)[:2]
    return winner, second, top - second

def first_price(bids):
    return ranking(bids)[0]

def dutch(bids, start=200, step=25):
    leader, top = ranking(bids)[0]
    for price in range(start, 0, -step):
        if top >= price:
            return leader, price
    return leader, 0

def english(bids):
    (winner, _), (_, second) = ranking(bids)[:2]
    return winner, second + 1  # на шаг выше второй ставки

bids = {'A': 120, 'B': 150, 'C': 90, 'D': 175}

winner, price, surplus = vickrey(bids)
print(f"Аукцион Викри: победил {winner}, платит {price}, излишек {surplus}")
print(f"Аукцион первой цены: {first_price(bids)}")
print(f"Голландский аукцион: {dutch(bids)}")
print(f"Английский аукцион: {english(bids)}")

# как меняется результат игрока B в зависимости от его ставки
value_b = 150
for bid in (150, 200):
    winner, price, _ = vickrey({**bids, 'B': bid})
    if winner == 'B':
        print(f"Ставка B = {bid}: победа, цена {price}, излишек {value_b - price}")
    else:
        print(f"Ставка B = {bid}: поражение, излишек 0")
