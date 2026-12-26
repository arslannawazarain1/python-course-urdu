# Matric result: which division?
percent = int(input("Enter your percentage: "))

if percent >= 60:
    print("First division")
elif percent >= 45:
    print("Second division")
elif percent >= 33:
    print("Third division")
else:
    print("Fail. Try again, you can do it!")

print("Result checked.")
