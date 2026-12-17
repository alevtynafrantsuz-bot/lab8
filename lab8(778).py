import random

low = 1
high = 100

secret = random.randint(low, high)

print(f"I have picked a number between {low} and {high}. Try to guess it!")

while True:
    try:
        guess = int(input("Your guess: "))
    except ValueError:
        print("Please enter a whole number")
        continue

    if guess < secret:
        print("My number is more")
    elif guess > secret:
        print("My number is less")
    else:
        print("Congratulations! Number guessed!")
        break
    