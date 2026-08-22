#importing clases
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

pygame.init()#initalizing pygame
pygame.mixer.init()#initalizing py game mixer
#setting sounds
move_sound= pygame.mixer.Sound("sounds/chess sounds/move.mp3")
invalid_sound=pygame.mixer.Sound("sounds/chess sounds/invalid.mp3")
win_sound=pygame.mixer.Sound("sounds/chess sounds/win.mp3")
check_sound=pygame.mixer.Sound("sounds/chess sounds/check.mp3")
click_sound= pygame.mixer.Sound("sounds/chess sounds/click.wav")
promotion_sound=pygame.mixer.Sound("sounds/chess sounds/promotion.mp3")
#creating clock object
clock = pygame.time.Clock()
# creating the main surface
win= pygame.display.set_mode((1000, 640))
pygame.display.set_caption("Chess Game")
# initalizing a game object
game= Game()
#creating a refrence to the actual 2D array in the Board object
board=game.board.board
#setting square size
square_size=80
#creating a dictonary that maches each piece string represntation to it's image
piece_images={}
for code in ["wP","wR","wN","wB","wQ","wK","bP","bR","bN","bB","bQ","bK"]:# peice name keys
    piece_images[code]=pygame.transform.scale(pygame.image.load(f"images/imgs/{code}.png").convert_alpha(),(square_size,square_size))
#creating a dictonary that maps each board position to its rect
board_squares={}
for r in range(8):#rows
    for c in range(8):#columns
        x=c* square_size# x_coordinate
        y= r*square_size# y_coordinate
        #creating rect object with a key of it's row and column placed at x and y with a square size
        board_squares[(r,c)]=pygame.Rect(x,y,square_size,square_size)
#drawing each rect in the main win with it's color 
def draw_Board():
    for (r,c),rect in board_squares.items():# looping through every rect in the board 
        color =(240,217,181) if(r+c)%2 ==0 else (181,136,99)# deciding the color baised on rows and columns
        pygame.draw.rect(win,color,rect)
# draw the pieces on each rect
def draw_pieces(board):
    #looping through the board 
    for row in range(8):
        for col in range(8):
            piece= board[row][col]# a piece object or none in this square
            if piece is not None:
                image=piece_images[str(piece)]# giving key to the dictonary by toString methode to return the piece's image
                rect = board_squares[(row,col)]# identfying the rect that holds the piece 
                win.blit(image,rect)# drawing the image on rect
#drawing legal moves
def draw_legal_moves(piece: Piece,position:Position):
    list= game.legal_moves(piece,position)
    for pos in list:
        r=pos.row
        c=pos.col
        pygame.draw.circle(win,(60,60,60,140),board_squares[(r,c)].center,10)
#instantiating promotion variabels
promotion_menu_surface=pygame.Surface((square_size*4,160))# creating a new surface for promotion
promotion_menu_rect=promotion_menu_surface.get_rect(center=(320,320))#geting the promotion surface rect
#creating a list for the rects represnting the clickable promotion options
promotion_rects=[]
for i in range(4):
    rect=pygame.Rect(i*square_size,80,square_size,square_size)# making a rect
    promotion_rects.append(rect)#appending it to the list
    color = (240,217,181,) if i%2==0 else (181,136,99)#decidong it's color
    pygame.draw.rect(promotion_menu_surface,color,rect)#drawing the rects on the promotion surface
# promotion text
promotion_menu_font=pygame.font.Font(None,36)
promotion_menu_text=promotion_menu_font.render("choose promotion!",True,"green")
promotion_menu_surface.blit(promotion_menu_text,(40,20))
#setting flags and variabels 
open_promotion_menu=False # a flag for showing the promotion menu
promotion_color=None # the color of the promoting playr to know what images to show
promotion_destination=None #destination of the piece that will promote
clicked_square=None # a tuple of (row,col) generated from the rect clicked by the player resets every time u click
starting_square=None # a Position object created from the clicked square tuple to detect if a player has already clicked to know that the next click is the destintion
invalid_square= None # a position object representing the currently selected starting square 
invalid= False # a flag to give order to display the invalid square higlight
checkmate=False # checkmate flag checked once eith every correct move so we dont call game.is_checkmate() multiple times
check=False # check flag 
run = True # a flag for the program
# Game Loop
while run:
    win.fill((140,103,200))# filling the window with black
    current_time=pygame.time.get_ticks()# getting time since pygamr.init() is called in milliseconds
    # event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:#closing the window
            run = False
        elif event.type == pygame.MOUSEBUTTONDOWN: #clicking 
            clicked = True
            mouse_pos= pygame.mouse.get_pos()
            if not checkmate:# if checkmate user can't click the board
                if(open_promotion_menu): # promotion move 
                    # converting the mouse position from window coordinates relative to the promotion menu
                    menu_mouse_pos = (
                        #subtracting them makes the coordinates start from the top left of the promotion menu rather than the main window
                        mouse_pos[0] - promotion_menu_rect.x, 
                        mouse_pos[1] - promotion_menu_rect.y
                        )
                    i=0 #counter
                    choosen_promotion=None # represents the piece choosen for promotion 
                    for rect in promotion_rects: # looping through promotion rects
                        if rect.collidepoint(menu_mouse_pos): # if the click is one of the promotion rects
                            choosen_promotion=i # the choosen promotion piece is represented by i 
                            break 
                        i+=1
                    if choosen_promotion == 0:#queen
                        game.Promote(promotion_destination,Queen(promotion_color))# calling promote methode from game class
                        open_promotion_menu= False # returning the flag to false
                    elif choosen_promotion == 1:#rook
                        game.Promote(promotion_destination,Rook(promotion_color))
                        open_promotion_menu= False
                    elif choosen_promotion == 2:#bishop
                        game.Promote(promotion_destination,Bishop(promotion_color))
                        open_promotion_menu= False
                    elif choosen_promotion == 3:#knight
                        game.Promote(promotion_destination,Knight(promotion_color))
                        open_promotion_menu= False
                    if choosen_promotion is not None: # if somting is choosen 
                        # playing sounds
                        promotion_sound.play()
                        if game.is_checkmate(game.turn):
                            checkmate=True
                            win_sound.play()
                            check_sound.play()
                        elif game.in_check(game.turn):
                            check=True
                            check_time=pygame.time.get_ticks()
                            check_sound.play()

                else: # normal move
                    clicked_square=None
                    for (row,col), rect in board_squares.items(): # looping through the board rects
                        if rect.collidepoint(mouse_pos):# getting the clicked rect
                            clicked_square=(row,col) # making the tuple for the clicked rect
                            break
                    if clicked_square is not None: # user clicked a board square 
                        pos=Position(clicked_square[0],clicked_square[1]) # creat a position object represnting the slected square
                        if starting_square is None:# from square (no former selected square)
                            # checking for square validity 
                            if game.invalid_square(game.turn,pos):
                                invalid_time= pygame.time.get_ticks()
                                invalid_sound.play()
                                invalid=True
                                invalid_square=clicked_square
                            else: # the square is valid
                                click_sound.play()
                                starting_square= pos # reffrenced to the position of the choosen square

                        else:#to square (selected square has a value)
                            From= starting_square # moving from this position
                            to=pos # the final destinatin position 
                            turn=game.turn
                            # making the move (methode will return true if move made and false if not)
                            if not game.make_a_move(game.turn,From,to):
                                # if the second click is to the same color or same square
                                if From.is_same_square(to) or (board[to.row][to.col] is not None and board[to.row][to.col].color == turn) :
                                    click_sound.play()
                                else:# a invalid move attempt
                                    invalid_time= pygame.time.get_ticks() # time the invalid move was clicked
                                    invalid_sound.play()
                                    invalid=True
                                    invalid_square=clicked_square # to higlight it with red as a messege
                            else:#move is made 
                                if(game.is_promotion(turn,to)): # checking if the move is promotion
                                    open_promotion_menu=True
                                    promotion_color=turn
                                    promotion_destination=to
                                    move_sound.play()
                                elif game.is_checkmate(game.turn): # move reslted in checkmate
                                    checkmate=True
                                    win_sound.play()
                                    check_sound.play()
                                elif game.in_check(game.turn) and not checkmate: # king is in check and not checkmated
                                    check=True
                                    check_sound.play()
                                    check_time=pygame.time.get_ticks()
                                else: # regular move
                                    move_sound.play()
                            starting_square=None # resting selected square after any type of click inside the board  
                    else:
                        starting_square=None #reseting starting square after clicks outside the chess board      
    draw_Board() # drawing the board
    draw_pieces(board) #drawing the pieces
    if checkmate:# checkmate 
        king_pos=game.board.get_king_position(game.turn) # getting the king pos
        pygame.draw.rect(win,"red",board_squares[(king_pos.row,king_pos.col)],4) #higlight the king
            
    if check and current_time-check_time<1000 and not checkmate:# in check and still under one second from that check
        king_pos=game.board.get_king_position(game.turn)
        pygame.draw.rect(win,"red",board_squares[(king_pos.row,king_pos.col)],4)# highligth the king
    # a starting square is selceted
    if starting_square is not None: 
        r=starting_square.row
        c=starting_square.col
        piece= board[r][c]
        draw_legal_moves(piece,starting_square)
        pygame.draw.rect(win,"green",board_squares[r,c],4)# hilight the choosen square
    #invalid square
    if invalid:
        if current_time-invalid_time<160:#higlight it for 0.16 seconds
            pygame.draw.rect(win,"red",board_squares[invalid_square],4)
        else:
            invalid= False
            invalid_time=0
    if(open_promotion_menu): # drawing the promorion menu based on the promoting color
        c="w" if promotion_color is Color.WHITE else "b"
        # attaching the images to the rects
        promotion_menu_surface.blit(piece_images[c+"Q"],promotion_rects[0])
        promotion_menu_surface.blit(piece_images[c+"R"],promotion_rects[1])
        promotion_menu_surface.blit(piece_images[c+"B"],promotion_rects[2])
        promotion_menu_surface.blit(piece_images[c+"N"],promotion_rects[3])
        win.blit(promotion_menu_surface,promotion_menu_rect)    
        pygame.draw.rect(win,"black",promotion_menu_rect,6)
    pygame.display.update() #updating the window
    clock.tick(60)# setting for 60 fps
pygame.quit()# closing pygame