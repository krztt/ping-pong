import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up display
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Bouncing Ball")

# Define colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# Ball properties
ball_radius = 20
ball_x = width // 2
ball_y = height // 2
ball_x_velocity = 3
ball_y_velocity = 0
gravity = 0.5
energy_loss = 0.9

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Update ball position
    ball_x += ball_x_velocity
    ball_y += ball_y_velocity

    # Apply gravity
    ball_y_velocity += gravity

    # Bounce off the ground
    if ball_y + ball_radius >= height:
        ball_y = height - ball_radius  # Reset position to ground level
        ball_y_velocity = -ball_y_velocity * energy_loss  # Reverse and reduce velocity

    # Bounce off the walls
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= width:
        ball_x_velocity = -ball_x_velocity  # Reverse x direction

    # Fill the screen with black
    screen.fill(BLACK)

    # Draw the ball
    pygame.draw.circle(screen, GREEN, (int(ball_x), int(ball_y)), ball_radius)

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(60)