# Free delivery on big orders
bill = int(input("Enter your bill in rupees: "))

if bill >= 2000:
    print("Great! Delivery is free.")
else:
    print("Delivery charges: Rs 150")
    print(f"Total to pay: Rs {bill + 150}")
