# One function, used inside a loop
def sale_price(price, percent):
    discount = price * percent // 100
    return price - discount

prices = [2000, 3500, 1200]

for price in prices:
    new_price = sale_price(price, 20)
    print(f"Rs {price} -> Rs {new_price}")
