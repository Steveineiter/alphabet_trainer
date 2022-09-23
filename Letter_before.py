from numpy import random

from Utility import print_help, print_failed_chars


def letter_before_game(random_seed: int):
    print_help()
    score = 0
    random.seed(random_seed)
    failed_chars = []
    while True:
        # Because the first letter should be "B", because there is nothing before "A"
        number = random.randint(24) + 1
        letter = 65 + number
        while True:
            guess = str(input(f"Before {chr(letter)} comes: "))
            guess = guess.upper()
            if guess == "QUIT":
                break
            elif guess == "HELP":
                print_help()
            elif guess == "SCORE":
                print(f"Your score: {score}")
            elif guess == "YIKES":
                print_failed_chars(failed_chars)
            elif guess == chr(letter - 1):
                print("Yes correct, nice! :)")
                score += 3
                break
            else:
                score -= 1
                print(f"Unluck, {chr(letter - 1)} would be the right answer.")
                failed_chars.append(chr(letter))
                break

        if guess == "QUIT":
            break
