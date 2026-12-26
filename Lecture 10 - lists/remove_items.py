# Removing items from a list
groceries = ["atta", "chawal", "doodh", "anday", "cheeni"]

groceries.remove("anday")       # remove by value
print(groceries)

last = groceries.pop()          # remove the last item
print("Bought:", last)
print(groceries)

first = groceries.pop(0)        # remove by position
print("Bought:", first)
print(groceries)
