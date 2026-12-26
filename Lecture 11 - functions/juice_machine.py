# return: the function gives something back
def make_juice(fruit, glasses):
    price = glasses * 150
    return f"{glasses} glass {fruit} juice, Rs {price}"

order1 = make_juice("mango", 2)
order2 = make_juice("orange", 1)

print(order1)
print(order2)
print(make_juice("anaar", 3))
