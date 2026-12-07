import sys
import pygame


class Ship:
    """Manage the ship."""

    def __init__(self, screen):
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Create ship rectangle
        self.rect = pygame.Rect(0, 0, 60, 40)
        self.rect.midleft = self.screen_rect.midleft

        self.speed = 5
        self.moving_up = False
        self.moving_down = False

    def update(self):
        """Update ship position."""
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed

        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(self.screen, (0, 255, 0), self.rect)


class Bullet:
    """Manage bullets fired from the ship."""

    def __init__(self, screen, ship):
        self.screen = screen

        self.rect = pygame.Rect(0, 0, 15, 3)
        self.rect.midleft = ship.rect.midright

        self.speed = 7

    def update(self):
        """Move bullet right."""
        self.rect.x += self.speed

    def draw(self):
        pygame.draw.rect(self.screen, (255, 0, 0), self.rect)


# Initialize pygame
pygame.init()

screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("Sideways Shooter")

bg_color = (230, 230, 230)

ship = Ship(screen)
bullets = []

# Main game loop
while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                ship.moving_up = True
            elif event.key == pygame.K_DOWN:
                ship.moving_down = True
            elif event.key == pygame.K_SPACE:
                bullets.append(Bullet(screen, ship))

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                ship.moving_up = False
            elif event.key == pygame.K_DOWN:
                ship.moving_down = False

    # Update ship
    ship.update()

    # Update bullets
    for bullet in bullets[:]:
        bullet.update()

        # Delete bullets off the screen
        if bullet.rect.left > screen.get_rect().right:
            bullets.remove(bullet)

    # Draw screen
    screen.fill(bg_color)

    ship.draw()

    for bullet in bullets:
        bullet.draw()

    pygame.display.flip()