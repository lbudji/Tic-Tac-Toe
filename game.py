import numpy as np

class Game:
    def __init__(self, size=3):
        self.size = size
        self.reset()

    def reset(self):
        self.board = np.zeros((self.size, self.size))
        self.current_player = -1
        self.winner = None
        self.game_over = False

    def make_move(self, row, col):
        if self.board[row, col] != 0 or self.game_over:
            return False

        self.board[row, col] = self.current_player

        if self.check_winner():
            self.winner = self.current_player
            self.game_over = True
        elif not np.any(self.board == 0):
            self.game_over = True
        else:
            self.current_player *= -1

        return True

    def check_winner(self):
        size = self.size

        for i in range(size):
            if abs(sum(self.board[i, :])) == size:
                return True
            if abs(sum(self.board[:, i])) == size:
                return True

        if abs(sum(np.diag(self.board))) == size:
            return True

        if abs(sum(np.diag(np.fliplr(self.board)))) == size:
            return True

        return False

    def get_empty_cells(self):
        return list(zip(*np.where(self.board == 0)))
