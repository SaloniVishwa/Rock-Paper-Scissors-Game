import tkinter as tk
import random

class RockPaperScissors:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Rock Paper Scissors")
        self.player_choice = None
        self.computer_choice = None
        self.result = tk.StringVar()
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Choose your move:", font=("Helvetica", 16)).pack(pady=10)
        button_frame = tk.Frame(self.root)
        button_frame.pack()
        choices = ["Rock", "Paper", "Scissors"]
        for choice in choices:
            button = tk.Button(button_frame, text=choice, command=lambda c=choice: self.play(c), font=("Helvetica", 14))
            button.pack(side=tk.LEFT, padx=10)
        self.result_label = tk.Label(self.root, textvariable=self.result, font=("Helvetica", 16))
        self.result_label.pack(pady=20)

    def play(self, player_choice):
        self.computer_choice = random.choice(["Rock", "Paper", "Scissors"])
        self.player_choice = player_choice
        self.determine_winner()

    def determine_winner(self):
        if self.player_choice == self.computer_choice:
            result_text = f"Both chose {self.player_choice}. It's a tie!"
        elif (self.player_choice == "Rock" and self.computer_choice == "Scissors") or \
             (self.player_choice == "Paper" and self.computer_choice == "Rock") or \
             (self.player_choice == "Scissors" and self.computer_choice == "Paper"):
            result_text = f"You win! {self.player_choice} beats {self.computer_choice}."
        else:
            result_text = f"You lose! {self.computer_choice} beats {self.player_choice}."
        self.result.set(f"You chose {self.player_choice}, computer chose {self.computer_choice}. {result_text}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = RockPaperScissors()
    game.run()