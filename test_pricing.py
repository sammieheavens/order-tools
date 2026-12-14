from pricing import order_total

def test_no_discount():
  assert order_total([10, 5.5]) == 15.5


def test_member_discount():
  assert order_total([20, 30], 10) == 45.0

