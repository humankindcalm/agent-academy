"""Kai's Café orders. Prices are in pounds."""


def apply_discount(price, voucher):
    """Take a voucher (in pounds) off a price."""
    return round(price - voucher, 2)


def order_total(prices):
    """Add up the prices in one order."""
    return round(sum(prices), 2)
