import tkinter
from numpy import random


def print_help():
    print("Enter \"help\" for help")
    print("Enter \"quit\" to quit")
    print("Enter \"score\" to display you score")
    print("Enter \"yikes\" to display letter where you didn't knew the next")


def print_failed_chars(failed_chars):
    failed_chars.sort()  # a b c c d
    i = 0
    occurrence_counter = 1
    while i < len(failed_chars):
        if (i + 1) >= len(failed_chars):
            print(f"{failed_chars[i]}: {occurrence_counter}") # TODO: problem wenn zB a b b oder nicth? xD
        elif failed_chars[i] != failed_chars[i + 1]:
            print(f"{failed_chars[i]}: {occurrence_counter}")
            occurrence_counter = 1
        else:
            occurrence_counter += 1
        i += 1


def abc_game():
    print_help()
    score = 0
    random.seed(2021)
    failed_chars = []
    while True:
        number = random.randint(24)  # Because the last letter should be "Y", because there is nothing after "z"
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


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    abc_game()
