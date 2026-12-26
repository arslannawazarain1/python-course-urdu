# What should the driver do?
light = input("Signal colour (red/yellow/green): ")

if light == "red":
    print("Stop!")
elif light == "yellow":
    print("Get ready...")
elif light == "green":
    print("Go, and drive safely.")
else:
    print("That is not a signal colour!")
