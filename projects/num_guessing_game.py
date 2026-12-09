import random

low = 1
high = 100
answer = random.randint(low,high)

guesses = 0

print("\n-------------- NUMBER GUESSING GAME --------------\n")
while True:
    try:
        number = int(input(f"Enter a number between {low} and {high}: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if number < low or number > high:
        print(f"Out of range! Please select between {low} and {high}.")
        continue

    guesses += 1

    if number == answer:
        print(f"Correct! The answer was {answer}")
        print(f"You guessed the number in {guesses} guesses.")
        break
    elif number > answer:
        print("Lower number please!")
    else:
        print("Higher number please!")

print("Thanks for playing!")                   