import tkinter as tk
from random import choice, random


def get_player_choice():
    while True:
        choice = input("Enter r for rock, p for paper, s for scissors or 'quit' to exit: ").lower()
        shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}
        choice = shortcuts.get(choice, choice)
        if choice in ["rock", "paper", "scissors", "quit"]:
            return choice
        else:
            print("Invalid choice. Please try again.")

def get_computer_choice():
    return choice(["rock", "paper", "scissors"])

def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "It's a tie!"
    if (
        (player_choice == "rock" and computer_choice == "scissors")
        or (player_choice == "paper" and computer_choice == "rock")
        or (player_choice == "scissors" and computer_choice == "paper")
    ):
        return "You win!"
    return "Computer wins!"

def main():
    player_score = 0
    computer_score = 0
    ties = 0
    rounds_played = 0

    root = tk.Tk()
    root.title("Rock, Paper, Scissors")
    root.resizable(False, False)

    score_label = tk.Label(
        root,
        text="Rounds played: 0\nPlayer wins: 0  |  Computer wins: 0  |  Ties: 0",
        font=("Arial", 14),
    )
    score_label.pack(pady=(16, 8))

    result_label = tk.Label(
        root, text="Choose rock, paper, or scissors!", font=("Arial", 12)
    )
    result_label.pack(pady=8)

    choices_frame = tk.Frame(root)
    choices_frame.pack(padx=16, pady=12)

    def play(player_choice):
        nonlocal player_score, computer_score, ties, rounds_played

        computer_choice = choice(["rock", "paper", "scissors"])
        result = determine_winner(player_choice, computer_choice)
        rounds_played += 1

        if result == "You win!":
            player_score += 1
        elif result == "Computer wins!":
            computer_score += 1
        else:
            ties += 1

        result_label.config(
            text=f"Round {rounds_played}: You chose {player_choice}. "
            f"Computer chose {computer_choice}.\n{result}"
        )
        score_label.config(
            text=f"Rounds played: {rounds_played}\n"
            f"Player wins: {player_score}  |  "
            f"Computer wins: {computer_score}  |  Ties: {ties}"
        )

    for game_choice in ("rock", "paper", "scissors"):
        tk.Button(
            choices_frame,
            text=game_choice.title(),
            width=10,
            command=lambda selected=game_choice: play(selected),
        ).pack(side=tk.LEFT, padx=4)

    def reset_score():
        nonlocal player_score, computer_score, ties, rounds_played
        player_score = computer_score = ties = rounds_played = 0
        score_label.config(
            text="Rounds played: 0\n"
            "Player wins: 0  |  Computer wins: 0  |  Ties: 0"
        )
        result_label.config(text="Choose rock, paper, or scissors!")

    tk.Button(root, text="Reset score", command=reset_score).pack(pady=(0, 16))

    root.mainloop()


if __name__ == "__main__":
    main()