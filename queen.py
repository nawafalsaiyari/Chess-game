

from Piece import Piece
from color import Color
from Position import Position
class Queen(Piece):
    def __init__(self, color):
        super().__init__(color)
        self.value=9
    
    def legal_move(self, board, From, to):
        return self.can_land_on(board,to) and (self.is_not_blocked_in_straight_line(board, From,to) or self.is_not_blocked_diagonally(board,From,to))
    def __str__(self):
        return "wQ" if self.color == Color.WHITE else "bQ"
    def cannadite_moves(self, board, position):
        return self.possible_moves_diagonally(board, position) + self.possible_stright_moves(board,position)