import pygame
import sys


class Rocket:
    """A class to manage the rocket."""

    def __init__(self, screen):
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Load the rocket image
        self.image = pygame.image.load('C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/image.bmp')
        self.rect = self.image.get_rect()

        # Start the rocket at the center of the screen
        self.rect.center = self.screen_rect.center

        # Movement flags
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

        self.speed = 5

    def update(self):
        """Update the rocket's position."""

        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.rect.x += self.speed

        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.speed

        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed

        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.speed
    def draw(self):
        """Draw the rocket."""
        self.screen.blit(self.image, self.rect)


# Initialize Pygame
pygame.init()

# Create screen
screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("Rocket")

# Create rocket
rocket = Rocket(screen)

# Background color
bg_color = (255, 255, 255)

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                rocket.moving_right = True
            elif event.key == pygame.K_a:
                rocket.moving_left = True
            elif event.key == pygame.K_w:
                rocket.moving_up = True
            elif event.key == pygame.K_s:
                rocket.moving_down = True

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                rocket.moving_right = False
            elif event.key == pygame.K_a:
                rocket.moving_left = False
            elif event.key == pygame.K_w:
                rocket.moving_up = False
            elif event.key == pygame.K_s:
                rocket.moving_down = False

    rocket.update()

    screen.fill(bg_color)
    rocket.draw()
    pygame.display.flip()