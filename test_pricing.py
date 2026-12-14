from pricing import order_total

def test_no_discount():
  assert order_total([10, 5.5]) == 15.5
