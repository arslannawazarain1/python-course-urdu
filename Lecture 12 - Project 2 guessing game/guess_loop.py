import random
random.seed(7)   # demo only: same secret every run, delete to play

secret = random.randint(1, 100)
guess = 0
tries = 0

while guess != secret:
    guess = int(input("Your guess: "))
    tries += 1
    if guess > secret:
        print("Too high!")
    elif guess < secret:
        print("Too low!")

print(f"Correct! It was {secret}. You took {tries} tries.")
