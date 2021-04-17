from numpy import random

from Utility import print_help, print_failed_chars

QUIT_GAME = 0

CORRECT_GUESS = 3
WRONG_GUESS = -1


def letter_shuffled_game():
    random.seed(2021)
    print_help()

    score = 0
    return_value = 1
    failed_chars = []
    while return_value != QUIT_GAME:
        first_number, second_number = (
            random.randint(25),
            random.randint(25),
        )
        while first_number == second_number:
            first_number = random.randint(25)

        first_letter = 65 + first_number
        second_letter = 65 + second_number
        return_value = handle_input(first_letter, second_letter, score, failed_chars)
        score += return_value


def handle_input(first_letter: chr, second_letter: chr, score, failed_chars):
    lower_letter = first_letter if first_letter < second_letter else second_letter

    while True:
        user_input = str(
            input(f"Is {chr(first_letter)} or {chr(second_letter)} first?: ")
        )
        user_input = user_input.upper()
        if user_input == "QUIT":
            break
        elif user_input == "HELP":
            print_help()
        elif user_input == "SCORE":
            print(f"Your score: {score}")
        elif user_input == "YIKES":
            print_failed_chars(failed_chars)
        elif user_input == chr(lower_letter):
            print("Yes correct, nice! :)")
            return CORRECT_GUESS
        else:
            # Map mit buchstabe und wieoft gefailed warad cool.
            print(f"Unluck, {chr(lower_letter)} would be first.")
            failed_chars.append(chr(lower_letter))
            return WRONG_GUESS

        if user_input == "QUIT":
            return QUIT_GAME
