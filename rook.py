from Piece import Piece
from color import Color
from Position import Position
class Rook (Piece):
    def __init__(self, color):
        super().__init__(color)
        self.first=True
        self.value = 5
    def legal_move(self, board, From, to):
        return self.is_strsight_line(From,to) and self.can_land_on(board,to) and self.is_not_blocked_in_straight_line(board,From,to)
    def __str__(self):
        return "wR" if self.color == Color.WHITE else "bR"
    def cannadite_moves(self, board, position):# returning list of positions
        return self.possible_stright_moves(board,position)