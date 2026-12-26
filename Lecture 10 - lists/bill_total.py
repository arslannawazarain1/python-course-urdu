# Loop over a list to add up a bill
prices = [120, 250, 90, 300, 40]
total = 0

for price in prices:
    print(f"Item price: Rs {price}")
    total = total + price

print(f"Total bill: Rs {total}")
print(f"Items: {len(prices)}")
