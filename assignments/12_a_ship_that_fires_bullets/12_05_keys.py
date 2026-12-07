import pygame
import sys

# Initialize Pygame
pygame.init()

# Create a window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Keys")

# Main loop
while True:
    for event in pygame.event.get():

        # Quit the program
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Print key values when keys are pressed
        elif event.type == pygame.KEYDOWN:
            print(event.key)

    # Draw the screen
    screen.fill((255, 255, 255))
    pygame.display.flip()