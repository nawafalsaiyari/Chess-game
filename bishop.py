from Piece import Piece
from color import Color
from Position import Position
class Bishop (Piece):
    def __init__ (self,color: Color):
        super().__init__(color)
        self.value=3
    def legal_move(self, board, From, to):
        return self.is_diagonal_path(From,to ) and self.can_land_on(board,to) and self.is_not_blocked_diagonally(board,From,to)
    def __str__(self):
        return "wB" if self.color == Color.WHITE else "bB"
    def cannadite_moves(self, board, position):
        return self.possible_moves_diagonally(board,position)