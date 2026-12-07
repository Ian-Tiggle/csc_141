import pygame
from random import randint
import sys

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Better Stars")

# Load and resize star image
star = pygame.image.load("C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/whstar.bmp")
star = pygame.transform.scale(star, (15, 15))

star_width = star.get_width()
star_height = star.get_height()

screen.fill((0, 0, 0))

# Draw stars in rows and columns with randomness
for y in range(0, 600, 30):
    for x in range(0, 800, 30):
        random_x = x + randint(-10, 10)
        random_y = y + randint(-10, 10)

        screen.blit(star, (random_x, random_y))

pygame.display.flip()

# Keep window open
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()