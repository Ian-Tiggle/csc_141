import sys
import pygame

pygame.init()

# Screen settings
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Raindrops")

# Load and resize raindrop image
raindrop = pygame.image.load("C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/whstar.bmp")
raindrop = pygame.transform.scale(raindrop, (20, 20))

raindrop_rect = raindrop.get_rect()

# Create grid of raindrops
raindrops = []

for y in range(0, 600, 40):
    for x in range(0, 800, 40):
        raindrops.append([x, y])

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move raindrops down
    for drop in raindrops:
        drop[1] += 1

    # Remove drops that have fallen off the screen
    raindrops = [drop for drop in raindrops if drop[1] < 600]

    # Draw screen
    screen.fill((135, 206, 235))  # Sky blue

    for x, y in raindrops:
        screen.blit(raindrop, (x, y))

    pygame.display.flip()