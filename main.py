from collections import defaultdict
from typing import List, Tuple
from math import inf
from datetime import datetime

# converts 2/3 -> 02/03
def normalize_date(date: str) -> str:
    date_list = date.split('/')
    a, b = date_list
    if int(a) < 10:
        a = '0' + a
    if int(b) < 10:
        b = '0' + b
    date = a + '/' + b
    return date


def portfolio_values(stocks: List[List[Tuple[str, int]]]) -> List[Tuple[str, int]]:

    N = len(stocks)
    data = defaultdict(lambda: defaultdict(int))

    for unique_idx, value in enumerate(stocks):
        for date_price in value:
            date, price = date_price
            date = normalize_date(date)
            data[date][unique_idx] = price

    current_price = defaultdict(int)
    daily_price = []

    for date in sorted(data):
        agg = 0
        for instrument in range(N):
            if instrument in data[date]:
                price = data[date][instrument]
                agg += price
                current_price[instrument] = price
            elif instrument in current_price:
                agg += current_price[instrument]
            else:
                agg += 0 

        daily_price.append((date, agg))

    return daily_price


def main():
    ans = portfolio_values([[('1/2', 100)], [('2/3', 100), ('2/2', 20)], [('2/3', 50)]])
    print(ans)

if __name__ == "__main__":
    main()
