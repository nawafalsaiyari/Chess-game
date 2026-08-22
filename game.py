from Piece import Piece
from pawn import Pawn
from king import King
from queen import Queen
from bishop import Bishop
from knight import Knight
from rook import Rook
from color import Color
from Position import Position
from board import Board
class Game:
    def __init__(self):
        self.last_from: Position=None
        self.last_to:Position=None
        self.last_piece=None
        self.board= Board()
        self.turn=Color.WHITE
        self.opponent= Color.BLACK
        
    def switch_turn(self):
        self.turn=Color.BLACK if self.turn==Color.WHITE else Color.WHITE
        self.opponent=Color.WHITE if self.turn == Color.BLACK else Color.BLACK
    def in_check(self,color):
        for r in range(8):
            for c in range(8):
                p =self.board.board[r][c]
                if(p is not None and p.color != color
                    and p.legal_move(self.board.board,Position(r,c),self.board.get_king_position(color))):
                    return True
        return False
    def king_not_safe_after_move(self,color, From,to):
        terminal = self.board.simulate_move(color,From,to)
        result = self.in_check(color)
        self.board.simulate_move(color,to, From)
        self.board.board[to.row][to.col]=terminal
        return result
    def is_checkmate(self,color):
        if(not self.in_check(color)):
            return False
        for row in range(8):
            for col in range(8):
                p=self.board.board[row][col]
                if (p is not None and p.color == color):
                    From=Position(row,col)
                    for r in range(8):
                        for c in range(8):
                            to=Position(r,c)
                            if((p.legal_move(self.board.board,From,to) or self.can_enpassant(From,to)) 
                               and not self.king_not_safe_after_move(color,From,to)):
                                return False
        return True
    def is_stalemate(self,color):
        if(self.in_check(color)):
            return False
        for row in range(8):
            for col in range(8):
                p=self.board.board[row][col]
                if (p is not None and p.color == color):
                    From=Position(row,col)
                    for r in range(8):
                        for c in range(8):
                            to=Position(r,c)
                            if((p.legal_move(self.board.board,From,to) or self.can_enpassant(From,to))  
                               and not self.king_not_safe_after_move(color,From,to)):
                                return False
    def is_castling(self,From,to):
        p=self.board.board[From.row][From.col]
        if(not isinstance(p,King)):
            return False
        if(abs(From.col-to.col)==2 and p.first):
            return True
        return False
    def can_castel(self,color,From,to):
        clear_path=False
        safe_through_path=True
        rook_validation=False
        p=self.board.board[From.row][From.col]
        if(self.in_check(color)):
            return False
        if(From.col-to.col<0):#king side
            if(p.is_not_blocked_in_straight_line(self.board.board,From,Position(From.row,7))):
                clear_path=True
            for i in range(5,7):
                king_to=Position(From.row,i)
                if(self.king_not_safe_after_move(color,From,king_to)):
                    safe_through_path=False      
            if(isinstance(self.board.board[From.row][7],Rook) and self.board.board[From.row][7].first):
                rook_validation=True
        else:
            if(p.is_not_blocked_in_straight_line(self.board.board,From,Position(From.row,0))):
                clear_path=True
            for i in range(3,1,-1):
                king_to=Position(From.row,i)
                if(self.king_not_safe_after_move(color,From,king_to)):
                    safe_through_path=False      
            if(isinstance(self.board.board[From.row][0],Rook) and self.board.board[From.row][0].first):
                rook_validation=True
        return clear_path and safe_through_path and rook_validation
    def castle(self,color,From,to):
        self.board.move(color,From,to)
        if(From.col-to.col<0):#king side
            rook_from=Position(From.row,7)
            rook_to=Position(From.row,to.col-1)
            self.board.move(color,rook_from,rook_to)
        else:
            rook_from=Position(From.row,0)
            rook_to=Position(From.row,to.col+1)
            self.board.move(color,rook_from,rook_to)
    def can_enpassant(self,From,to):
        if(not isinstance(self.last_piece,Pawn) or not isinstance(self.board.board[From.row][From.col],Pawn)):#check pawns
            return False
        if(not(abs(From.col-to.col) ==1 and abs(From.row-to.row)==1)):#check correct move 
            return False
        if(not(From.row== self.last_to.row and to.col == self.last_from.col)):#next to each other
            return False
        if(not(abs(self.last_from.row-self.last_to.row)==2)):
            return False
        return True
    def enpassant(self,color,From,to):
        self.board.move(color,From,to)
        self.board.board[self.last_to.row][self.last_to.col]=None
    def king_not_safe_after_enpassant(self,color,From,to):
        captured = self.board.board[self.last_to.row][self.last_to.col]
        self.board.board[self.last_to.row][self.last_to.col]=None
        self.board.simulate_move(color,From,to)
        result= self.in_check(color)
        self.board.simulate_move(color,to,From)
        self.board.board[self.last_to.row][self.last_to.col]= captured
        return result
    def is_promotion(self,color,to):
        row= 7 if color == Color.BLACK else 0
        if(to.row==row and isinstance(self.board.board[to.row][to.col],Pawn)):
            return True
        else:
            return False
    def Promote(self,position,piece_obj:Piece):
        self.board.board[position.row][position.col]= piece_obj
    def make_a_move(self,color,From:Position,to):
        p:Piece=self.board.board[From.row][From.col]
        moved=False
        if(self.invalid_square(color,From) or From.is_same_square(to)):
            return False
        elif(self.is_castling(From,to) and self.can_castel(color,From,to)):
            self.castle(color,From,to)
            moved=True
        elif(self.can_enpassant(From,to) and not self.king_not_safe_after_enpassant(color,From,to)):
            self.enpassant(color,From,to)
            moved=True
        elif(p.legal_move(self.board.board,From,to) and not self.king_not_safe_after_move(color,From,to)):
            self.board.move(color,From,to)
            moved=True
        if(moved):
            self.last_piece=p
            self.last_from=From
            self.last_to=to
            self.switch_turn()
            return True
        else:
            return False
    def invalid_square(self,color,From):
        p:Piece=self.board.board[From.row][From.col]
        return (p is None or p.color != color)
    def legal_moves(self , piece:Piece, position):
        moves=piece.cannadite_moves(self.board.board,position)
        list= [pos 
                for pos in moves 
                if not self.king_not_safe_after_move(piece.color ,position,pos) ]
        if isinstance(piece, King):# adding castling moves
            if self.can_castel(piece.color,position,Position(position.row,0)):# queen side 
                list.append(Position(position.row,2))
            if self.can_castel(piece.color,position,Position(position.row,7)):# queen side 
                list.append(Position(position.row,6))
        if isinstance(piece,Pawn):# adding enpassunt moves
            step= -1 if piece.color == Color.WHITE else 1
            try:
                p1=Position(position.row+step,position.col-1)
            except:
                p1=None
            if p1 is not None and self.can_enpassant(position,p1) and not self.king_not_safe_after_enpassant(piece.color,position,p1):
                list.append(p1)
            try:
                p2=Position(position.row+step,position.col+1)
            except:
                p2=None
            if p2 is not None and self.can_enpassant(position,p2) and not self.king_not_safe_after_enpassant(piece.color,position,p2):
                list.append(p2)

        return list