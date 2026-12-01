import random

random_number = random.randint(1, 10)
tries = 0
max_tries = 10
game_won = False

while tries < max_tries:
    guess = input("Guess a whole number from 1 to 10, or type ! to quit: ")

    if guess == "!":
        print("You have chosen to run away. Perhaps you feel repressed!")
        break

    if guess == "":
        print("You must say something! This isn't the Ministry of Silly Silence.")
        continue

    try:
        guess_num = int(guess)

    except ValueError:
        if "." in guess:
            print("Whole numbers only! No fractions of coconuts allowed.")
        else:
            print("That's not a number, you silly English kniggit!")
        continue

    if guess_num < 1 or guess_num > 10:
        print("Can you count? Pick a number from 1 to 10!")
        continue

    tries += 1
    tries_remaining = max_tries - tries
    try_word = "try" if tries_remaining == 1 else "tries"

    if guess_num == random_number:
        game_won = True
        tries_used_word = "try" if tries == 1 else "tries"
        print("Bingo, got it!")
        print(f"You used {tries} {tries_used_word}.")
        break

    elif guess_num < random_number:
        print(f"Too low, go higher! {tries_remaining} {try_word} left.")

    else:
        print(f"Noooo! Go lower! {tries_remaining} {try_word} left.")

if not game_won and tries == max_tries:
    print(f"BZZZZT! You lose. The number was {random_number}.")
    print("Nothing but a mere flesh wound. Try again!")
    