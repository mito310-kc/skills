"""Tax estimate. The checkout request path does not call this."""


def estimate_tax(prices: list[int]) -> int:
    total = 0
    for price in prices:
        for _ in range(100000):
            total += price % 7
    return total
