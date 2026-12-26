import random
random.seed(7)   # demo only: same secret every run, delete to play
secret = random.randint(1, 100)
won = False

for attempt in range(1, 8):
    guess = int(input(f"Try {attempt} of 7: "))
    if guess == secret:
        won = True
        break
    elif guess > secret:
        print("Too high!")
    else:
        print("Too low!")
if won:
    print(f"Mubarak ho! You won in {attempt} tries.")
else:
    print(f"Game over! The number was {secret}.")
