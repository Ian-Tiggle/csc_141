import sys
import pygame

# Initialize pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sideways Shooter")

# Colors
BG_COLOR = (230, 230, 230)

# Images


ship = pygame.image.load("C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/Star-Lord Deluxe Avatar.bmp")
ship = pygame.transform.scale(ship, (200, 200))

alien = pygame.image.load("C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/image.bmp")
alien = pygame.transform.scale(alien, (100, 100))

ship_rect = ship.get_rect()
ship_rect.midleft = screen.get_rect().midleft

alien_rect = alien.get_rect()

# Bullet settings
bullets = []
bullet_width = 15
bullet_height = 4
bullet_color = (60, 60, 60)

# Movement flags
moving_up = False
moving_down = False

# Create alien fleet
aliens = []

alien_spacing_y = alien_rect.height + 20

for y in range(50, SCREEN_HEIGHT - 50, alien_spacing_y):
    x = SCREEN_WIDTH - alien_rect.width - 50
    aliens.append([x, y])

clock = pygame.time.Clock()

# Main game loop
while True:

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_w:
                moving_up = True

            elif event.key == pygame.K_s:
                moving_down = True

            elif event.key == pygame.K_SPACE:
                bullet = pygame.Rect(
                    ship_rect.right,
                    ship_rect.centery,
                    bullet_width,
                    bullet_height
                )
                bullets.append(bullet)

        elif event.type == pygame.KEYUP:

            if event.key == pygame.K_w:
                moving_up = False

            elif event.key == pygame.K_s:
                moving_down = False

    # Move ship
    if moving_up and ship_rect.top > 0:
        ship_rect.y -= 5

    if moving_down and ship_rect.bottom < SCREEN_HEIGHT:
        ship_rect.y += 5

    # Move bullets
    for bullet in bullets[:]:
        bullet.x += 8

        if bullet.left > SCREEN_WIDTH:
            bullets.remove(bullet)

    # Move aliens
    for alien_pos in aliens:
        alien_pos[0] -= 1

    # Collision detection
    for bullet in bullets[:]:

        for alien_pos in aliens[:]:

            current_alien = alien.get_rect()
            current_alien.x = alien_pos[0]
            current_alien.y = alien_pos[1]

            if bullet.colliderect(current_alien):

                if bullet in bullets:
                    bullets.remove(bullet)

                if alien_pos in aliens:
                    aliens.remove(alien_pos)

                break

    # Draw screen
    screen.fill(BG_COLOR)

    # Draw ship
    screen.blit(ship, ship_rect)

    # Draw bullets
    for bullet in bullets:
        pygame.draw.rect(screen, bullet_color, bullet)

    # Draw aliens
    for alien_pos in aliens:
        screen.blit(alien, alien_pos)

    # Win condition
    if len(aliens) == 0:
        print("You win!")
        pygame.quit()
        sys.exit()

    pygame.display.flip()
    clock.tick(60)