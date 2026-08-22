from Piece import Piece
from color import Color
from Position import Position
class King (Piece):
    def __init__(self,color):
        super().__init__(color)
        self.first=True
    def legal_move(self, board, From, to):
        return (abs(From.row-to.row) <=1 and abs(From.col-to.col) <=1) and self.can_land_on(board,to)
    def __str__(self):
        return "wK" if self.color == Color.WHITE else "bK"
    def cannadite_moves(self, board, position):
        list=[]
        directions=[(-1,-1),(-1,0),(-1,1),(1,0),(1,1),(1,-1),(0,-1),(0,1)]
        for r,c in directions:
            try:
                p=Position(position.row+r,position.col+c)
            except ValueError:
                p=None
            if p is not None and self.legal_move(board,position,p):
                list.append(p)
        return list
