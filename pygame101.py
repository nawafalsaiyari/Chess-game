from Piece import Piece
import pygame
from game import Game
from board import Board
from pawn import Pawn
from king import King
from queen import Queen
from bishop import Bishop
from knight import Knight
from rook import Rook
from color import Color
from Position import Position

pygame.init()
pygame.mixer.init()
move_sound= pygame.mixer.Sound("sounds/chess sounds/move.mp3")
invalid_sound=pygame.mixer.Sound("sounds/chess sounds/invalid.mp3")
win_sound=pygame.mixer.Sound("sounds/chess sounds/win.mp3")
winner=None
checkmate_font=pygame.font.Font(None,20)
checkmate_text= checkmate_font.render("checkmate! "+ str(winner)+" WON!",True,"black")
clock = pygame.time.Clock()
win= pygame.display.set_mode((640, 640))
pygame.display.set_caption("Chess Game")
game= Game()
board=game.board.board
square_size=80
piece_images={}
for code in ["wP","wR","wN","wB","wQ","wK","bP","bR","bN","bB","bQ","bK"]:
    piece_images[code]=pygame.transform.scale(pygame.image.load(f"images/imgs/{code}.png").convert_alpha(),(square_size,square_size))
board_squares={}
for r in range(8):
    for c in range(8):
        x=c* square_size
        y= r*square_size
        board_squares[(r,c)]=pygame.Rect(x,y,square_size,square_size)
def draw_Board():
    for (r,c),rect in board_squares.items():
        color =(240,217,181) if(r+c)%2 ==0 else (181,136,99)
        pygame.draw.rect(win,color,rect)
def draw_pieces(board):
    for row in range(8):
        for col in range(8):
            piece= board[row][col]
            if piece is not None:
                image=piece_images[str(piece)]
                rect = board_squares[(row,col)]
                win.blit(image,rect)
selected_square=None
invalid_square= None
invalid_until=0
invalid_displat_time=500
invalid= False
checkmate=False
def play(clicked_square):
     if game.is_checkmate(game.turn):
          return
     if clicked_square is not None:
                     pos=Position(clicked_square[0],clicked_square[1])
                     if selected_square is None:# from square
                         if game.invalid_square(game.turn,pos):#user chose invalid square 
                             invalid_time= pygame.time.get_ticks()
                             invalid_sound.play()
                             invalid=True
                             invalid_square=clicked_square
                         else:
                             selected_square= pos
                     else:#to square
                         From= selected_square
                         to=pos
                         if not game.make_a_move(game.turn,From,to):
                             invalid_time= pygame.time.get_ticks()
                             invalid_sound.play()
                             invalid=True
                             invalid_square=clicked_square
                         selected_square=None
                         move_sound.play()
                         if game.is_checkmate(game.turn):
                             checkmate=True
run = True
while run:
    win.fill((0,0,0))
    current_time=pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos= pygame.mouse.get_pos()
            for (row,col), rect in board_squares.items():
                if rect.collidepoint(mouse_pos):
                    clicked_square=(row,col)
                    break
            play(clicked_square)         

    draw_Board()
    draw_pieces(board)
    if invalid and current_time-invalid_time>1000:
        pygame.draw.rect(win,"red",board_squares[invalid_square],4)
        invalid= False
        invalid_time=0
    if checkmate:
        win_sound.play()
        checkmate=False
        
    pygame.display.update()
    clock.tick(60)
pygame.quit()