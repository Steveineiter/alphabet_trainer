from numpy import random

from Utility import print_help, print_failed_chars


def letter_after_game():
    print_help()
    score = 0
    random.seed(2021)
    failed_chars = []
    while True:
        number = random.randint(
            24
        )  # Because the last letter should be "Y", because there is nothing after "z"
        letter = 65 + number
        while True:
            guess = str(input(f"After {chr(letter)} comes: "))
            guess = guess.upper()
            if guess == "QUIT":
                break
            elif guess == "HELP":
                print_help()
            elif guess == "SCORE":
                print(f"Your score: {score}")
            elif guess == "YIKES":
                print_failed_chars(failed_chars)
            elif guess == chr(letter + 1):
                print("Yes correct, nice! :)")
                score += 3
                break
            else:
                score -= 1
                # Map mit buchstabe und wieoft gefailed warad cool.
                failed_chars.append(chr(letter))

        if guess == "QUIT":
            break
