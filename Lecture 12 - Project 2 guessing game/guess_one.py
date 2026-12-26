import random
random.seed(7)   # demo only: same secret every run, delete to play

secret = random.randint(1, 100)
guess = int(input("Guess a number from 1 to 100: "))

if guess > secret:
    print("Too high!")
elif guess < secret:
    print("Too low!")
else:
    print("Wow, you got it in one try!")
