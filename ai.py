import random
import numpy as np

class AI:

    def __init__(self, difficulty="hard"):
        self.difficulty = difficulty

    def get_move(self, game):
        if self.difficulty == "easy":
            return self.random_move(game)
        elif self.difficulty == "medium":
            return self.medium_move(game)
        else:
            return self.minimax_move(game)

    def random_move(self, game):
        return random.choice(game.get_empty_cells())

    def medium_move(self, game):
        # tente de gagner
        for move in game.get_empty_cells():
            game.board[move] = 1
            if game.check_winner():
                game.board[move] = 0
                return move
            game.board[move] = 0

        # sinon aléatoire
        return self.random_move(game)

    def minimax_move(self, game):
        best_score = -999
        best_move = None

        for move in game.get_empty_cells():
            game.board[move] = 1
            score = self.minimax(game, False)
            game.board[move] = 0

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def minimax(self, game, is_maximizing):
        if game.check_winner():
            return 1 if not is_maximizing else -1

        if not game.get_empty_cells():
            return 0

        if is_maximizing:
            best = -999
            for move in game.get_empty_cells():
                game.board[move] = 1
                score = self.minimax(game, False)
                game.board[move] = 0
                best = max(best, score)
            return best
        else:
            best = 999
            for move in game.get_empty_cells():
                game.board[move] = -1
                score = self.minimax(game, True)
                game.board[move] = 0
                best = min(best, score)
            return best
