from Piece import Piece
from pawn import Pawn
from king import King
from queen import Queen
from bishop import Bishop
from knight import Knight
from rook import Rook
from color import Color
from Position import Position
class Board:
    def __init__(self):
        self.board= []
        self.initlize_board()
        self.place_pieces()
        self.king_Position= {Color.WHITE: self.find_king_position(Color.WHITE), 
                             Color.BLACK: self.find_king_position(Color.BLACK)}
    def initlize_board(self):
        for r in range(8):
            row=[]
            for c in range(8):
                row.append(None)
            self.board.append(row)
    def place_pieces(self):
        for i in range(8):
            self.board[6][i]= Pawn(Color.WHITE)
            self.board[1][i]= Pawn(Color.BLACK)
        self.board[0][4]= King(Color.BLACK)
        self.board[0][3]= Queen(Color.BLACK)
        self.board[0][2]= Bishop(Color.BLACK)
        self.board[0][1]= Knight(Color.BLACK)
        self.board[0][0]= Rook(Color.BLACK)
        self.board[0][5]= Bishop(Color.BLACK)
        self.board[0][6]= Knight(Color.BLACK)
        self.board[0][7]= Rook(Color.BLACK)
        self.board[7][4]= King(Color.WHITE)
        self.board[7][3]= Queen(Color.WHITE)
        self.board[7][2]= Bishop(Color.WHITE)
        self.board[7][1]= Knight(Color.WHITE)
        self.board[7][0]= Rook(Color.WHITE)
        self.board[7][5]= Bishop(Color.WHITE)
        self.board[7][6]= Knight(Color.WHITE)
        self.board[7][7]= Rook(Color.WHITE)
    def simulate_move(self,c,From,to):
        p = self.board[From.row][From.col]
        captuerd =  self.board[to.row][to.col]
        self.board[to.row][to.col]= p
        self.board[From.row][From.col]=None
        if isinstance(p,King):
            self.king_Position[c]=Position(to.row,to.col)
        return captuerd
    def move(self, c:Color,From:Position, to:Position):
        p = self.board[From.row][From.col]
        self.board[to.row][to.col]= p
        self.board[From.row][From.col]=None
        if isinstance(p,King):
            self.king_Position[c]=Position(to.row,to.col)
            if p.first:
                p.first=False
        if isinstance(p,Rook) or isinstance(p,Pawn):
            if p.first:
                p.first=False
       
    def get_king_position(self,c:Color)->Position:
        return self.king_Position[c]
    def find_king_position(self,color:Color)-> Position:
        for r in range(8):
            for c in range(8):
                if self.board[r][c] is not None and isinstance(self.board[r][c],King) and self.board[r][c].color is color:
                    return Position(r,c)
    def get_piece_at(self,position):
        return self.board[position.row][position.col]