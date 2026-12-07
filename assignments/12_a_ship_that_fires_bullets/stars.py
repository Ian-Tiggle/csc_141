import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Stars")

# Load star image
star = pygame.image.load("C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/whstar.bmp")
star = pygame.transform.scale(star, (20, 20))

star_rect = star.get_rect()

# Create a list of random star positions
stars = []
for _ in range(100):  # Number of stars
    x = random.randint(0, 800 - star_rect.width)
    y = random.randint(0, 600 - star_rect.height)
    stars.append((x, y))

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((0, 0, 0))

    # Draw all stars
    for x, y in stars:
        screen.blit(star, (x, y))

    pygame.display.flip()