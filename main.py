import pygame as pg
import math

#initialize pg
pg.init
# display
screen = pg.display.set_mode(( 800 , 600))
pg.display.set_caption('ping-pong')



#players
player1_img = pg.image.load('ping-pong/ping-pong.png')
player1X = 10
player1Y = 300
player1Y_change = 0

def player1(x,y):
    screen.blit(player1_img,(x,y))

player2_img = pg.image.load('ping-pong/sport-equipment.png')
player2X = 730
player2Y = 300
player2Y_change = 0 

def player2(x,y):
    screen.blit(player2_img, (x, y))


ball_img = pg.image.load('ping-pong/medicine-ball (1).png')
ballY = 300
ballX = 400
ball_x_velocity = 0.3
ball_y_velocity = 0.2

def ball(x,y):
    screen.blit(ball_img, (x,y))

def isCollision( player1Y, player1X, player2Y, player2X, ballY, ballX):
    distance = math.sqrt((math.pow(ballY - player1Y,2)) + (math.pow(ballX + player1X), 2)) or math.sqrt((math.pow(ballY - player2Y,2)) + (math.pow(ballX - player2X), 2))
    if distance > 27:
        return True

    else:
        return False










# run looping
running = True
while running:
    screen.fill((100, 100, 100))

    for event in pg.event.get():

        if event.type == pg.QUIT:
            running = False
        
        #key
        if event.type == pg.KEYDOWN:
            if event.key ==pg.K_UP:
                player2Y_change = -0.2

            if event.key == pg.K_DOWN:
                player2Y_change = 0.2

            if event.key == pg.K_w:
                player1Y_change = -0.2
            if event.key == pg.K_s:
                player1Y_change = 0.2
        if event.type == pg.KEYUP:
            if event.key == pg.K_UP or event.key == pg.K_DOWN:
                player2Y_change = 0
        
            if event.key == pg.K_w or event.key == pg.K_s:
                player1Y_change = 0
    if ballX - 24 <= 0 or ballX + 24 >= 776:
        ball_x_velocity = -ball_x_velocity
    elif ballY - 24 <= 0 or ballY +24 >= 576:
        ball_y_velocity = -ball_y_velocity
    

    if isCollision(player1Y, player1X, ballY, ballX) or isCollision(player2Y, player2X, ballY, ballX):
        ball_x_velocity = -ball_x_velocity



    player1Y += player1Y_change
    if player1Y <= 0:
        player1Y = 0
    elif player1Y >=536:
        player1Y =536
    player2Y += player2Y_change
    if player2Y <= 0:
        player2Y = 0
    elif player2Y >=536:
        player2Y =536


    ballX += ball_x_velocity
    ballY += ball_y_velocity


    

    player1( player1X, player1Y)
    player2( player2X, player2Y)
    ball (ballX, ballY)
    pg.display.update()

    




