import pygame
import sys

# Initialize Pygame
pygame.init()

# Create a screen object
screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("Blue Sky")

# Set the background color (sky blue)
bg_color = (135, 206, 235)

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Redraw the screen during each pass through the loop
    screen.fill(bg_color)