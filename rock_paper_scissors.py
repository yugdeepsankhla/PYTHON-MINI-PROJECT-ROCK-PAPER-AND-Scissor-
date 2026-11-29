"""
Rock, Paper, Scissors (Best of N)
---------------------------------
A console game for BCA Semester 3 (Python).

Modes:
    1. Play against the computer
    2. Play against a friend (two players)

Rules:
    - Rock beats Scissors, Scissors beats Paper, Paper beats Rock.
    - The player who wins the most rounds out of N wins the match.
    - N must be an odd number (1, 3, 5, 7 ...) so there is always a winner.

Only the Python standard library is used (random).
"""

import random

CHOICES = ["rock", "paper", "scissors"]
SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors"}


# ---------------------------------------------------------------------------
# Input functions
# ---------------------------------------------------------------------------
def get_positive_odd_number(prompt):
    """Ask for an odd whole number greater than 0 and return it."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) > 0 and int(text) % 2 == 1:
            return int(text)
        print("Please enter an odd number such as 1, 3, 5 or 7.")


def get_name(prompt):
    """Ask for a name. Use a default if the input is empty."""
    name = input(prompt).strip()
    return name if name else "Player"


def get_choice(player_name):
    """Ask a player for rock, paper or scissors (or r / p / s)."""
    while True:
        text = input(f"{player_name}, choose rock (r), paper (p) or scissors (s): ").strip().lower()
        if text in SHORTCUTS:
            return SHORTCUTS[text]
        if text in CHOICES:
            return text
        print("Invalid choice. Type r, p, s, or the full word.")


# ---------------------------------------------------------------------------
# Game logic
# ---------------------------------------------------------------------------
def decide_round(choice1, choice2):
    """
    Return 1 if the first choice wins, 2 if the second wins, 0 for a draw.
    """
    if choice1 == choice2:
        return 0
    winning_pairs = {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")}
    if (choice1, choice2) in winning_pairs:
        return 1
    return 2


def computer_choice():
    """The computer picks a random option."""
    return random.choice(CHOICES)


def play_match(mode, best_of):
    """
    Play rounds until one side has won more than half of 'best_of' rounds.
    mode: 1 = vs computer, 2 = vs friend.
    """
    if mode == 1:
        name1 = get_name("Enter your name: ")
        name2 = "Computer"
    else:
        name1 = get_name("Enter name of Player 1: ")
        name2 = get_name("Enter name of Player 2: ")

    wins_needed = best_of // 2 + 1
    score1 = 0
    score2 = 0
    round_no = 0

    print(f"\nBest of {best_of} rounds. First to {wins_needed} wins the match!")

    while score1 < wins_needed and score2 < wins_needed:
        round_no += 1
        print(f"\n--- Round {round_no} ---")

        if mode == 1:
            choice1 = get_choice(name1)
            choice2 = computer_choice()
        else:
            choice1 = get_choice(name1)
            choice2 = get_choice(name2)

        print(f"{name1} chose {choice1}.")
        print(f"{name2} chose {choice2}.")

        result = decide_round(choice1, choice2)
        if result == 1:
            score1 += 1
            print(f"{name1} wins this round!")
        elif result == 2:
            score2 += 1
            print(f"{name2} wins this round!")
        else:
            print("This round is a draw.")

        print(f"Score: {name1} {score1} - {score2} {name2}")

    print("\n=== MATCH OVER ===")
    if score1 > score2:
        print(f"{name1} wins the match {score1} - {score2}!")
    else:
        print(f"{name2} wins the match {score2} - {score1}!")


def main():
    """Main loop: show the menu and play matches until the player quits."""
    print("=== ROCK, PAPER, SCISSORS ===")
    while True:
        print("\nMenu")
        print("1. Play against the computer")
        print("2. Play against a friend")
        print("3. Exit")
        option = input("Choose an option (1-3): ").strip()

        if option in ("1", "2"):
            best_of = get_positive_odd_number("Play best of how many rounds? (odd number): ")
            play_match(int(option), best_of)
        elif option == "3":
            print("Thanks for playing. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
