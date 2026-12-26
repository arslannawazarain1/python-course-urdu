# Adding items to a list
groceries = ["atta", "chawal", "doodh"]

groceries.append("cheeni")      # add at the end
print(groceries)

groceries.insert(0, "dahi")     # add at position 0
print(groceries)

groceries[2] = "basmati chawal" # change an item
print(groceries)
print("Total items:", len(groceries))
