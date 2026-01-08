import pygame as pg
import math

# Initialize Pygame
pg.init()

# Display settings
screen = pg.display.set_mode((800, 600))
pg.display.set_caption('Ping-Pong')

# Colors
WHITE = (255, 255, 255)

#score
score1 = 0
score2 = 0

# Player 1 settings
player1_img = pg.image.load('ping-pong.png')
player1X = 10
player1Y = 300
player1Y_change = 0

def player1(x, y):
    screen.blit(player1_img, (x, y))

# Player 2 settings
player2_img = pg.image.load('sport-equipment.png')
player2X = 730
player2Y = 300
player2Y_change = 0

def player2(x, y):
    screen.blit(player2_img, (x, y))

# Ball settings
ball_img = pg.image.load('medicine-ball (1).png')
ballX = 400
ballY = 300
ball_x_velocity = 0.2
ball_y_velocity = 0.2

def ball(x, y):
    screen.blit(ball_img, (x, y))

# Collision detection
def isCollision(playerY, playerX, ballY, ballX):
    # Player paddle dimensions
    player_width = player1_img.get_width()
    player_height = player1_img.get_height()

    # Ball dimensions
    ball_radius = 24

    # Collision check: If the ball's rectangle intersects the player's paddle
    if (ballX + ball_radius > playerX and ballX - ball_radius < playerX + player_width) and \
       (ballY + ball_radius > playerY and ballY - ball_radius < playerY + player_height):
        return True
    return False

# Run game loop
running = True
while running:
    screen.fill(WHITE)

    # Event handling
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        
        # Key events
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_UP:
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

    # Ball boundary collision
    if ballX - 24 <= 0:
        ballX = 400
        ballY = 300
        score1 += 1
        print('player 2: ' ,score1)

    if  ballX + 24 >= 776:
        ballX = 400
        ballY = 300
        score2 += 1 
        print('player 1: ' ,score2)       
    if ballY - 24 <= 0 or ballY + 24 >= 576:
        ball_y_velocity = -ball_y_velocity
        
        

    # Check for collisions with paddles
    if isCollision(player1Y, player1X, ballY, ballX) or isCollision(player2Y, player2X, ballY, ballX):
        ball_x_velocity = -ball_x_velocity  # Reverse ball direction on collision

    # Player movement updates
    player1Y += player1Y_change
    player2Y += player2Y_change

    # Prevent players from going out of bounds
    player1Y = max(0, min(536, player1Y))
    player2Y = max(0, min(536, player2Y))

    # Update ball position
    ballX += ball_x_velocity
    ballY += ball_y_velocity

    # Draw everything
    player1(player1X, player1Y)
    player2(player2X, player2Y)
    ball(ballX, ballY)

    # Update the screen
    pg.display.update()

# Quit Pygame
pg.quit()
