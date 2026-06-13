import random

print("🎮 Welcome to Guess the Number Game!")

secret_number = random.randint(1, 20)
tries = 0
max_tries = 5

while True:
    guess = int(input("Guess a number: "))
    tries += 1

    if guess == secret_number:
        print(f"Correct! 🎉 You won in {tries} tries")
        break
    elif guess > secret_number:
        print("Too high 📈")
    else:
        print("Too low 📉")

    if tries >= max_tries:
        print(f"Game Over 💀 The number was {secret_number}")
        break