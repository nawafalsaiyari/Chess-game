from __future__ import annotations
from color import Color
from abc import ABC, abstractmethod
from typing import List
from Position import Position

class Piece(ABC):
    def __init__(self,color: Color):
        self.color=color
    
    @abstractmethod
    def legal_move(self, board, From:Position, to:Position)->bool:
        pass

    def is_diagonal_path(self, From: Position, to:Position)->bool:
        return abs(From.row-to.row) == abs(From.col- to.col)
    
    def is_strsight_line(self, From: Position, to:Position)->bool:
        return From.row == to.row or From.col ==to.col
    def is_not_blocked_in_straight_line(self,board:List[List[Piece | None]], From:Position ,to:Position)->bool:
        if not self.is_strsight_line(From,to):
            return False
        if From.row==to.row:#moving horizontally.
            row_step=0
            if From.col>to.col:#moving left.
                col_step=-1
            else: #moiving right.
                col_step=1
        else:#moiving verticaly.
            col_step=0
            if From.row>to.row:#moving up.
                row_step= -1
            else:#moving down 
                row_step=1
        current_row= From.row + row_step
        current_col= From.col + col_step
        while current_row != to.row or current_col != to.col:
            if board[current_row][current_col] is not None:
                return False
            current_row +=row_step
            current_col +=col_step
        return True
    
    def is_not_blocked_diagonally(self,board:List[List[Piece | None]], From:Position ,to:Position)->bool:
        if  not self.is_diagonal_path(From,to):# extra verification.
            return False
        row_diff=From.row-to.row
        col_diff=From.col-to.col   
        if row_diff>0:#moving up
            row_step=-1
        else:#moving dwon.
            row_step=1
        if col_diff>0: # moving left
                col_step=-1
        else:#moving right
                col_step=1   
        current_row= From.row + row_step
        current_col= From.col + col_step
        while current_row != to.row or current_col != to.col:
            if board[current_row][current_col] is not None:
                return False
            current_row +=row_step
            current_col +=col_step
        return True  
    
    def can_land_on(self, board:List[List[Piece|None]],to:Position)->bool:
            return self.can_eat(board,to) or board[to.row][to.col] is None
    
    def can_eat(self,board:List[List[Piece|None]], to:Position)->bool:
        return board[to.row][to.col] is not None and board[to.row][to.col].color != self.color 
    