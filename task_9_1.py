from random import randint

secret = randint(1, 100)
attempts = 10
guessed = False

print("I picked a number from 1 to 100. You have 10 attempts.")

for attempt in range(1, attempts + 1):
    guess = int(input(f"Attempt {attempt}/{attempts}. Your guess: "))

    if guess == secret:
        print(f"Congratulations! You guessed the number {secret} in {attempt} attempts.")
        guessed = True
        break
    elif guess < secret:
        print("The secret number is greater.")
    else:
        print("The secret number is less.")

if not guessed:
    print(f"You lost. All 10 attempts are used. The number was {secret}.")