from __future__ import annotations
class Position :
    def __init__(self,row:int, col:int):
        self.row =row
        self.col = col
        if not (0<= self.row <=7 and 0<= self.col <=7):
            raise ValueError("Invalid square")
        self.square:str = chr(col + ord('a')) + str(8 - row)
    def from_square_notation(self,cls,square:str):
        c:int=ord(square[0])-ord('a')
        r:int=8-(int(square[1]))
        return cls(r,c)
    def is_same_square(self, p:Position)-> bool:
        return p.row==self.row and p.col == self.col
    
    def same_coordonates(self, r: int, c:int)->bool :
        return self.row==r and self.col==c
