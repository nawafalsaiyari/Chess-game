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
check_sound=pygame.mixer.Sound("sounds/chess sounds/check.mp3")
click_sound= pygame.mixer.Sound("sounds/chess sounds/click.wav")
promotion_sound=pygame.mixer.Sound("sounds/chess sounds/promotion.mp3")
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
promotion_menu_surface=pygame.Surface((square_size*4,160))
promotion_menu_rect=promotion_menu_surface.get_rect(center=(320,320))
promotion_rects=[]
for i in range(4):
    rect=pygame.Rect(i*square_size,80,square_size,square_size)
    promotion_rects.append(rect)
    color = (240,217,181,) if i%2==0 else (181,136,99)
    pygame.draw.rect(promotion_menu_surface,color,rect)
promotion_menu_font=pygame.font.Font(None,36)
promotion_menu_text=promotion_menu_font.render("choose promotion!",True,"green")
promotion_menu_surface.blit(promotion_menu_text,(40,20))
                        
promotion_menu_status=False
promotion_color=None
promotion_destination=None
clicked_square=None
selected_square=None
invalid_square= None
invalid_until=0
invalid_display_time=500
invalid= False
checkmate=False
check=False
run = True
while run:
    win.fill((0,0,0))
    current_time=pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos= pygame.mouse.get_pos()
            if not checkmate:
                if(promotion_menu_status):
                    menu_mouse_pos = (
                        mouse_pos[0] - promotion_menu_rect.x,
                        mouse_pos[1] - promotion_menu_rect.y
                        )
                    i=0
                    choosen_promotion=None
                    for rect in promotion_rects:
                        if rect.collidepoint(menu_mouse_pos):
                            choosen_promotion=i
                            break
                        i+=1
                    if choosen_promotion == 0:#queen
                        game.Promote(promotion_destination,Queen(promotion_color))
                        promotion_menu_status= False
                    elif choosen_promotion == 1:#rook
                        game.Promote(promotion_destination,Rook(promotion_color))
                        promotion_menu_status= False
                    elif choosen_promotion == 2:#bishop
                        game.Promote(promotion_destination,Bishop(promotion_color))
                        promotion_menu_status= False
                    elif choosen_promotion == 3:#knight
                        game.Promote(promotion_destination,Knight(promotion_color))
                        promotion_menu_status= False
                    if choosen_promotion is not None:
                        promotion_sound.play()
                        if game.is_checkmate(game.turn):
                            checkmate=True
                            win_sound.play()
                            check_sound.play()
                        if game.in_check(game.turn):
                            check=True
                            check_time=pygame.time.get_ticks()
                            check_sound.play()

                else:
                    clicked_square=None
                    for (row,col), rect in board_squares.items():
                        if rect.collidepoint(mouse_pos):
                            clicked_square=(row,col)
                            break
                    if clicked_square is not None:
                        pos=Position(clicked_square[0],clicked_square[1])
                        if selected_square is None:# from square
                            if game.invalid_square(game.turn,pos):#user chose invalid square 
                                invalid_time= pygame.time.get_ticks()
                                invalid_sound.play()
                                invalid=True
                                invalid_square=clicked_square
                            else:
                                click_sound.play()
                                selected_square= pos

                        else:#to square
                            From= selected_square
                            to=pos
                            turn=game.turn
                            if not game.make_a_move(game.turn,From,to):
                                if From.is_same_square(to) or (board[to.row][to.col] is not None and board[to.row][to.col].color == turn) :
                                    click_sound.play()
                                else:
                                    invalid_time= pygame.time.get_ticks()
                                    invalid_sound.play()
                                    invalid=True
                                    invalid_square=clicked_square
                            else:#move is made 
                                if(game.is_promotion(turn,to)):
                                    promotion_menu_status=True
                                    promotion_color=turn
                                    promotion_destination=to
                                    move_sound.play()
                                elif game.is_checkmate(game.turn):
                                    checkmate=True
                                    win_sound.play()
                                    check_sound.play()
                                elif game.in_check(game.turn) and not checkmate:
                                    check=True
                                    check_sound.play()
                                    check_time=pygame.time.get_ticks()
                                else:
                                    move_sound.play()
                            selected_square=None
                        
    draw_Board()
    draw_pieces(board)
    if checkmate:
        king_pos=game.board.get_king_position(game.turn)
        pygame.draw.rect(win,"red",board_squares[(king_pos.row,king_pos.col)],4)
            
    if check and current_time-check_time<1000 and not checkmate:
        king_pos=game.board.get_king_position(game.turn)
        pygame.draw.rect(win,"red",board_squares[(king_pos.row,king_pos.col)],4)
    if selected_square is not None:
           pygame.draw.rect(win,"green",board_squares[clicked_square],4)
    if invalid:
        if current_time-invalid_time<160:
            pygame.draw.rect(win,"red",board_squares[invalid_square],4)
        else:
            invalid= False
            invalid_time=0
    if(promotion_menu_status):
        c="w" if promotion_color is Color.WHITE else "b"
        promotion_menu_surface.blit(piece_images[c+"Q"],promotion_rects[0])
        promotion_menu_surface.blit(piece_images[c+"R"],promotion_rects[1])
        promotion_menu_surface.blit(piece_images[c+"B"],promotion_rects[2])
        promotion_menu_surface.blit(piece_images[c+"N"],promotion_rects[3])
        win.blit(promotion_menu_surface,promotion_menu_rect)    
        pygame.draw.rect(win,"black",promotion_menu_rect,6)
    pygame.display.update()
    clock.tick(60)
pygame.quit()