def order_total(prices, discount=0):
  subtotal = sum(prices)
  return round(subtotal - subtotal * discount, / 100, 2)
