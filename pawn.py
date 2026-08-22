from Piece import Piece
from color import Color
from Position import Position
class Pawn (Piece):
    def __init__(self,color:Color):
        super().__init__(color)
        self.value = 1
        self.first= True
    def legal_move(self, board, From, to):
        return (self.is_moving_forward(From,to) 
                and self.is_same_column(From,to) 
                and(self.moving_1_square(From,to) or self.can_move_2squares(From,to))
                and self.is_not_blocked_in_straight_line(board,From,to)
                and self.can_land_on(board,to) 
                or self.can_eat(board,From,to))
    def is_moving_forward(self,From: Position, to: Position)->bool:
        row_diff = From.row- to.row
        if self.color== Color.WHITE:
            return row_diff>0
        else:
            return row_diff<0
    def can_eat(self, board, From, to):
        row_diff= From.row - to.row
        col_diff= From.col - to.col
        if not self.is_moving_forward(From,to) or abs(row_diff) != 1 or abs(col_diff) != 1:
            return False 
        return super().can_eat(board,to)
    def is_same_column(self,From: Position,to: Position)->bool:
        return From.col == to.col
    def can_move_2squares(self,From:Position,to:Position)->bool:
        if abs(From.row-to.row) != 2:
            return False
        return self.first
    def moving_1_square(self,From:Position,to:Position)->bool:
        return abs(From.row-to.row) == 1
    def can_land_on(self, board,to):
        return board[to.row][to.col] is None
    def __str__(self):
        return "wP" if self.color == Color.WHITE else "bP"
    def cannadite_moves(self, board, position):
        step = -1 if self.color is Color.WHITE else 1
        p1=p2=p3=p4=None
        list=[]
        try:
            p1=Position(position.row+step,position.col)
        except ValueError:
            pass
        try:
            p2=Position(position.row+(2*step),position.col)
        except ValueError:
            pass
        try:
            p3=Position(position.row+step,position.col+1)
        except ValueError:
            pass
        try:
            p4=Position(position.row+step,position.col-1)
        except ValueError:
            pass
        list.append(p1)
        list.append(p2)
        list.append(p3)
        list.append(p4)
        for p in [p1,p2,p3,p4]:
            if p is None or not self.legal_move(board,position,p):
                list.remove(p)
        return list