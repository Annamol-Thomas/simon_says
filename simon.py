import tkinter as tk
import random

class SimonGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Simon Memory Game")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

        # Game variables
        self.colors = ["red", "blue", "green", "yellow"]
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.is_playing = False

        # Score label
        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 16))
        self.score_label.pack(pady=10)

        # Frame for buttons
        self.frame = tk.Frame(root)
        self.frame.pack(pady=20)

        # Color buttons
        self.buttons = {}
        self.create_buttons()

        # Status label
        self.status_label = tk.Label(root, text="Press Start to Play", font=("Arial", 14))
        self.status_label.pack(pady=10)

        # Control buttons
        self.start_button = tk.Button(root, text="Start Game", font=("Arial", 12), command=self.start_game)
        self.start_button.pack(pady=5)

        self.reset_button = tk.Button(root, text="Reset", font=("Arial", 12), command=self.reset_game)
        self.reset_button.pack(pady=5)

    def create_buttons(self):
        positions = [(0,0), (0,1), (1,0), (1,1)]

        for color, pos in zip(self.colors, positions):
            btn = tk.Button(self.frame, bg=color, width=12, height=6,
                            command=lambda c=color: self.user_click(c))
            btn.grid(row=pos[0], column=pos[1], padx=5, pady=5)
            self.buttons[color] = btn

    def start_game(self):
        if not self.is_playing:
            self.sequence = []
            self.score = 0
            self.update_score()
            self.is_playing = True
            self.next_round()

    def next_round(self):
        self.user_sequence = []
        self.sequence.append(random.choice(self.colors))
        self.status_label.config(text="Watch the sequence!")
        self.root.after(1000, self.play_sequence)

    def play_sequence(self):
        delay = 0
        for color in self.sequence:
            self.root.after(delay, lambda c=color: self.flash_button(c))
            delay += 800
        self.root.after(delay, lambda: self.status_label.config(text="Your turn!"))

    def flash_button(self, color):
        original = self.buttons[color]["bg"]
        self.buttons[color].config(bg="white")
        self.root.after(400, lambda: self.buttons[color].config(bg=original))

    def user_click(self, color):
        if not self.is_playing:
            return

        self.user_sequence.append(color)
        self.flash_button(color)

        if self.user_sequence[-1] != self.sequence[len(self.user_sequence)-1]:
            self.game_over()
            return

        if len(self.user_sequence) == len(self.sequence):
            self.score += 1
            self.update_score()
            self.status_label.config(text="Correct! Next round...")
            self.root.after(1000, self.next_round)

    def update_score(self):
        self.score_label.config(text=f"Score: {self.score}")

    def game_over(self):
        self.status_label.config(text=f"Game Over! Final Score: {self.score}")
        self.is_playing = False

    def reset_game(self):
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.update_score()
        self.status_label.config(text="Press Start to Play")
        self.is_playing = False


if __name__ == "__main__":
    root = tk.Tk()
    game = SimonGame(root)
    root.mainloop()