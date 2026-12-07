import sys
import pygame

pygame.init()

# Screen settings
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Steady Rain")

# Load raindrop image
raindrop = pygame.image.load('C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/whstar.bmp')
raindrop = pygame.transform.scale(raindrop, (20, 20))

drop_width = raindrop.get_width()
drop_height = raindrop.get_height()

# Create grid of raindrops
raindrops = []

for y in range(0, 600, 40):
    for x in range(0, 800, 40):
        raindrops.append([x, y])

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move raindrops down
    for drop in raindrops:
        drop[1] += 2

        # When a drop leaves the screen,
        # move it to the top
        if drop[1] >= 600:
            drop[1] = 0

    # Draw everything
    screen.fill((135, 206, 235))

    for x, y in raindrops:
        screen.blit(raindrop, (x, y))

    pygame.display.flip()