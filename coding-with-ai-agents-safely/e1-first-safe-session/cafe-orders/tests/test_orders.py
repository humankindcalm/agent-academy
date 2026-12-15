from orders import apply_discount, order_total


def test_no_voucher():
    assert apply_discount(3.20, 0) == 3.20


def test_voucher_takes_pounds_off():
    assert apply_discount(6.50, 2.00) == 4.50


def test_order_total():
    assert order_total([3.20, 2.80]) == 6.00


def test_order_total_empty():
    assert order_total([]) == 0


def test_discount_never_below_zero():
    assert apply_discount(3.00, 5.00) >= 0
