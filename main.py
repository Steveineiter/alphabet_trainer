import tkinter
from Letter_after import letter_after_game


def game_selection():
    print("What game do you want to play?")
    print("Enter 1 for letter after")
    print("Enter 2 for letter after")
    print("Enter 3 for letter after\n")
    while True:
        try:
            guess = int(input(f"Your choice: "))
        except ValueError:
            print("Invalid input, please enter 1, 2 or 3.")
            continue

        if guess == 1:
            letter_after_game()
        elif guess == 2:
            assert False, "Need to be implemented"
        elif guess == 3:
            assert False, "Need to be implemented"
        else:
            print("Invalid input, please enter 1, 2 or 3.")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    game_selection()
