# break: stop the loop as soon as the goal is reached
saved = 0

for month in range(1, 13):
    saved += 1500
    print(f"Month {month}: Rs {saved}")
    if saved >= 7000:
        print("Goal reached! Time to buy the phone.")
        break
