import tkinter
from Letter_after import letter_after_game
from Letter_before import letter_before_game
from Letter_shuffled import letter_shuffled_game


def game_selection():
    random_seed = 69_420
    print("What game do you want to play?")
    print("Enter 1 for letter after")
    print("Enter 2 for letter before")
    print("Enter 3 for letter shuffled")
    print("Enter 5 to change the seed ")
    print("Enter 9 to quit the game")
    print("==============================\n")

    while True:
        try:
            print("Enter 1 (letter before), 2 (letter after), 3 (letter shuffled), 5 (change seed) or "
                  "9 (quit the game).")
            guess = int(input(f"Your game choice: "))
        except ValueError:
            print("Invalid input, please enter 1 (letter before), 2 (letter after), 3 (letter shuffled)"
                  ", 5 (change seed) or 9 (quit the game).")
            continue

        if guess == 5:
            random_seed = int(input(f"Enter the random seed your want: "))
        elif guess == 1:
            letter_after_game(random_seed)
        elif guess == 2:
            letter_before_game(random_seed)
        elif guess == 3:
            letter_shuffled_game(random_seed)
        elif guess == 9:
            break
        else:
            print("Invalid input, please enter 1 (letter before), 2 (letter after), 3 (letter shuffled), "
                  "5 (change seed)or 9 (quit the game).")


if __name__ == "__main__":
    game_selection()
