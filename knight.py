from Piece import Piece
from color import Color
from Position import Position
class Knight (Piece):
    def __init__ (self,color):
        super().__init__(color)
        self.value=3
    def legal_move(self, board, From, to):
        return self.can_land_on(board,to) and self.is_moving_L_shape(From,to)
    def is_moving_L_shape(self,From,to):
        return (abs(From.row-to.row)==1 and abs(From.col-to.col)==2) or (abs(From.row-to.row)==2 and abs(From.col-to.col)==1)
    def __str__(self):
        return "wN" if self.color == Color.WHITE else "bN"