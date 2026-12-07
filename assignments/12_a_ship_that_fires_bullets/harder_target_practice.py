import sys
import pygame

pygame.init()

# -------------------
# Screen
# -------------------
WIDTH = 1200
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Challenging Target Practice")

clock = pygame.time.Clock()

# -------------------
# Colors
# -------------------
BG_COLOR = (230, 230, 230)
BLACK = (0, 0, 0)
GREEN = (0, 180, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
WHITE = (255, 255, 255)

# -------------------
# Font
# -------------------
font = pygame.font.SysFont(None, 48)

# -------------------
# Ship
# -------------------
ship = pygame.Rect(
    50,
    HEIGHT // 2,
    60,
    60
)

# -------------------
# Target
# -------------------
target = pygame.Rect(
    WIDTH - 100,
    HEIGHT // 2,
    40,
    120
)

starting_target_speed = 4
target_speed = starting_target_speed
target_direction = 1

# -------------------
# Bullets
# -------------------
bullets = []
bullet_speed = 70

# -------------------
# Stats
# -------------------
misses = 0
score = 0

# -------------------
# Game State
# -------------------
game_active = False

# -------------------
# Play Button
# -------------------
play_button = pygame.Rect(
    WIDTH // 2 - 100,
    HEIGHT // 2 - 30,
    200,
    60
)

moving_up = False
moving_down = False


def start_game():
    global misses
    global score
    global game_active
    global target_speed
    global target_direction

    misses = 0
    score = 0

    target_speed = starting_target_speed
    target_direction = 1

    bullets.clear()

    ship.centery = HEIGHT // 2
    target.centery = HEIGHT // 2

    game_active = True


# -------------------
# Main Loop
# -------------------
while True:

    # -------------------
    # Event Handling
    # -------------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if not game_active:
                if play_button.collidepoint(event.pos):
                    start_game()

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_w:
                moving_up = True

            elif event.key == pygame.K_s:
                moving_down = True

            elif event.key == pygame.K_SPACE and game_active:

                bullet = pygame.Rect(
                    ship.right,
                    ship.centery - 2,
                    20,
                    5
                )

                bullets.append(bullet)

        elif event.type == pygame.KEYUP:

            if event.key == pygame.K_w:
                moving_up = False

            elif event.key == pygame.K_s:
                moving_down = False

    # -------------------
    # Game Updates
    # -------------------
    if game_active:

        # Move ship
        if moving_up and ship.top > 0:
            ship.y -= 6

        if moving_down and ship.bottom < HEIGHT:
            ship.y += 6

        # Move target
        target.y += target_speed * target_direction

        if target.top <= 0:
            target_direction = 1

        if target.bottom >= HEIGHT:
            target_direction = -1

        # Move bullets
        for bullet in bullets[:]:

            bullet.x += bullet_speed

            # Target hit
            if bullet.colliderect(target):

                bullets.remove(bullet)
                score += 1

                # Increase difficulty
                target_speed += 0.5

            # Missed shot
            elif bullet.left > WIDTH:

                bullets.remove(bullet)
                misses += 1

        # Game over after 3 misses
        if misses >= 3:
            game_active = False

    # -------------------
    # Draw Screen
    # -------------------
    screen.fill(BG_COLOR)

    if game_active:

        # Ship
        pygame.draw.rect(
            screen,
            BLUE,
            ship
        )

        # Target
        pygame.draw.rect(
            screen,
            RED,
            target
        )

        # Bullets
        for bullet in bullets:
            pygame.draw.rect(
                screen,
                BLACK,
                bullet
            )

        # Score
        score_text = font.render(
            f"Hits: {score}",
            True,
            BLACK
        )

        miss_text = font.render(
            f"Misses: {misses}/3",
            True,
            BLACK
        )

        speed_text = font.render(
            f"Speed: {target_speed:.1f}",
            True,
            BLACK
        )

        screen.blit(score_text, (20, 20))
        screen.blit(miss_text, (20, 70))
        screen.blit(speed_text, (20, 120))

    else:

        pygame.draw.rect(
            screen,
            GREEN,
            play_button
        )

        button_text = font.render(
            "Play",
            True,
            WHITE
        )

        button_rect = button_text.get_rect(
            center=play_button.center
        )

        screen.blit(
            button_text,
            button_rect
        )

        title = font.render(
            "Challenging Target Practice",
            True,
            BLACK
        )

        title_rect = title.get_rect(
            center=(WIDTH // 2,
                    HEIGHT // 2 - 100)
        )

        screen.blit(title, title_rect)

        message = font.render(
            "Miss 3 shots and the game ends",
            True,
            BLACK
        )

        message_rect = message.get_rect(
            center=(WIDTH // 2,
                    HEIGHT // 2 - 150)
        )

        screen.blit(message, message_rect)

    pygame.display.flip()
    clock.tick(60)