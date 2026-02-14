import tkinter as tk
import json
import os
from game import Game
from ai import AI
from sounds import Sounds

BOARD_SIZE = 600

class TicTacToeUI:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe PRO")

        self.canvas = tk.Canvas(self.root, width=BOARD_SIZE, height=BOARD_SIZE)
        self.canvas.pack()

        self.game = Game()
        self.ai = AI("hard")
        self.mode = "AI"

        self.load_stats()
        self.create_buttons()
        self.draw_board()

        self.canvas.bind("<Button-1>", self.handle_click)

    # ----------------------
    # Stats
    # ----------------------

    def load_stats(self):
        if os.path.exists("stats.json"):
            with open("stats.json", "r") as f:
                self.stats = json.load(f)
        else:
            self.stats = {"X": 0, "O": 0, "ties": 0}

    def save_stats(self):
        with open("stats.json", "w") as f:
            json.dump(self.stats, f)

    # ----------------------
    # UI
    # ----------------------

    def create_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack()

        tk.Button(frame, text="Restart", command=self.restart).pack(side="left")
        tk.Button(frame, text="PVP", command=self.set_pvp).pack(side="left")
        tk.Button(frame, text="AI", command=self.set_ai).pack(side="left")

    def draw_board(self):
        self.canvas.delete("all")
        size = BOARD_SIZE // 3
        for i in range(1,3):
            self.canvas.create_line(i*size,0,i*size,BOARD_SIZE)
            self.canvas.create_line(0,i*size,BOARD_SIZE,i*size)

    def draw_symbol(self, row, col):
        size = BOARD_SIZE // 3
        cx = col*size + size//2
        cy = row*size + size//2
        offset = size//3

        if self.game.current_player == -1:
            self.canvas.create_line(cx-offset,cy-offset,cx+offset,cy+offset,width=5,fill="red")
            self.canvas.create_line(cx-offset,cy+offset,cx+offset,cy-offset,width=5,fill="red")
        else:
            self.canvas.create_oval(cx-offset,cy-offset,cx+offset,cy+offset,width=5,outline="blue")

    # ----------------------
    # Gameplay
    # ----------------------

    def handle_click(self, event):
        if self.game.game_over:
            self.restart()
            return

        size = BOARD_SIZE // 3
        row = event.y // size
        col = event.x // size

        if self.game.make_move(row, col):
            Sounds.click()
            self.draw_symbol(row, col)

            if self.game.game_over:
                self.handle_game_end()
            elif self.mode == "AI":
                self.root.after(300, self.ai_turn)

    def ai_turn(self):
        move = self.ai.get_move(self.game)
        if move:
            self.game.make_move(*move)
            Sounds.click()
            self.draw_symbol(*move)

            if self.game.game_over:
                self.handle_game_end()

    def handle_game_end(self):
        if self.game.winner == -1:
            self.stats["X"] += 1
            Sounds.win()
        elif self.game.winner == 1:
            self.stats["O"] += 1
            Sounds.win()
        else:
            self.stats["ties"] += 1
            Sounds.tie()

        self.save_stats()

        text = "Tie!"
        if self.game.winner == -1:
            text = "X Wins!"
        elif self.game.winner == 1:
            text = "O Wins!"

        self.canvas.create_text(
            BOARD_SIZE/2, BOARD_SIZE/2,
            text=text,
            font=("Arial", 40, "bold"),
            fill="green"
        )

    def restart(self):
        self.game.reset()
        self.draw_board()

    def set_pvp(self):
        self.mode = "PVP"

    def set_ai(self):
        self.mode = "AI"

    def run(self):
        self.root.mainloop()
