import sys
import pygame


class Character:
    """A class to manage the game character."""

    def __init__(self, screen):
        self.screen = screen

        # Load the character image
        self.image = pygame.image.load("C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/Star-Lord Deluxe Avatar.bmp")

        # Get the image rectangle
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Start the character at the center of the screen
        self.rect.center = self.screen_rect.center

    def draw_character(self):
        """Draw the character at its current location."""
        self.screen.blit(self.image, self.rect)


# Initialize pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("Game Character")

# Match this color to the background color of your bitmap
bg_color = (255, 255, 255)  # white

# Create the character
character = Character(screen)

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Draw the background
    screen.fill(bg_color)

    # Draw the character
    character.draw_character()

    # Display the screen
    pygame.display.flip()