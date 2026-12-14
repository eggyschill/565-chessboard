from django.conf import settings
from django.db import models

from . import board as chess_board


class Game(models.Model):
    # one saved game per user
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="game"
    )
    board = models.JSONField(default=chess_board.initial_board)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Game for {self.user}"

    def rows(self):
        return chess_board.board_rows(self.board)

    def move(self, src, dst):
        self.board = chess_board.apply_move(self.board, src, dst)
        self.save()

    def reset(self):
        self.board = chess_board.initial_board()
        self.save()
