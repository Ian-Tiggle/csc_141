import sys
import pygame

# -----------------------------
# Initialize game
# -----------------------------
pygame.init()

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)
pygame.display.set_caption("Sideways Shooter")

clock = pygame.time.Clock()

# -----------------------------
# Colors
# -----------------------------
BG_COLOR = (230, 230, 230)
TEXT_COLOR = (0, 0, 0)
BULLET_COLOR = (60, 60, 60)

# -----------------------------
# Images
# -----------------------------
ship = pygame.image.load(
    "C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/Star-Lord Deluxe Avatar.bmp"
)
ship = pygame.transform.scale(ship, (200, 200))

alien = pygame.image.load(
    "C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/image.bmp"
)
alien = pygame.transform.scale(alien, (100, 100))

ship_rect = ship.get_rect()
ship_rect.midleft = screen.get_rect().midleft

# -----------------------------
# Font
# -----------------------------
font = pygame.font.SysFont(None, 48)

# -----------------------------
# Game stats
# -----------------------------
ship_hits = 0
max_ship_hits = 3

aliens_destroyed = 0

# -----------------------------
# Game state
# -----------------------------
game_active = False

# -----------------------------
# Bullets
# -----------------------------
bullets = []

bullet_width = 15
bullet_height = 4
bullet_speed = 10

# -----------------------------
# Movement flags
# -----------------------------
moving_up = False
moving_down = False

# -----------------------------
# Aliens
# -----------------------------
aliens = []


def create_fleet():
    """Create a new alien fleet."""
    aliens.clear()

    for y in range(50, SCREEN_HEIGHT - 50, 70):
        for x in range(800, SCREEN_WIDTH - 50, 80):
            aliens.append([x, y])


def start_game():
    """Start or restart the game."""
    global game_active
    global ship_hits
    global aliens_destroyed

    game_active = True

    ship_hits = 0
    aliens_destroyed = 0

    bullets.clear()

    create_fleet()

    ship_rect.midleft = screen.get_rect().midleft


# -----------------------------
# Main loop
# -----------------------------
while True:

    # -------------------------
    # Event handling
    # -------------------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_w:
                moving_up = True

            elif event.key == pygame.K_s:
                moving_down = True

            elif event.key == pygame.K_SPACE and game_active:

                bullet = pygame.Rect(
                    ship_rect.right,
                    ship_rect.centery,
                    bullet_width,
                    bullet_height
                )

                bullets.append(bullet)

            elif event.key == pygame.K_p:

                if not game_active:
                    start_game()

        elif event.type == pygame.KEYUP:

            if event.key == pygame.K_w:
                moving_up = False

            elif event.key == pygame.K_s:
                moving_down = False

    # -------------------------
    # Draw background
    # -------------------------
    screen.fill(BG_COLOR)

    # -------------------------
    # Start screen
    # -------------------------
    if not game_active:

        title = font.render(
            "Press P to Play",
            True,
            TEXT_COLOR
        )

        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2)
        )

        screen.blit(title, title_rect)

        pygame.display.flip()
        clock.tick(60)
        continue

    # -------------------------
    # Move ship
    # -------------------------
    if moving_up and ship_rect.top > 0:
        ship_rect.y -= 5

    if moving_down and ship_rect.bottom < SCREEN_HEIGHT:
        ship_rect.y += 5

    # -------------------------
    # Move bullets
    # -------------------------
    for bullet in bullets[:]:

        bullet.x += bullet_speed

        if bullet.left > SCREEN_WIDTH:
            bullets.remove(bullet)

    # -------------------------
    # Move aliens
    # -------------------------
    for alien_pos in aliens[:]:

        alien_pos[0] -= 1

        alien_rect = alien.get_rect()
        alien_rect.x = alien_pos[0]
        alien_rect.y = alien_pos[1]

        # Alien hits ship
        if alien_rect.colliderect(ship_rect):

            ship_hits += 1
            aliens.remove(alien_pos)

            print(
                f"Ship hit! Lives left: "
                f"{max_ship_hits - ship_hits}"
            )

        # Alien escapes
        elif alien_rect.right < 0:

            ship_hits += 1
            aliens.remove(alien_pos)

            print(
                f"Alien escaped! Lives left: "
                f"{max_ship_hits - ship_hits}"
            )

    # -------------------------
    # Bullet collisions
    # -------------------------
    for bullet in bullets[:]:

        for alien_pos in aliens[:]:

            alien_rect = alien.get_rect(
                topleft=(alien_pos[0],
                         alien_pos[1])
            )

            if bullet.colliderect(alien_rect):

                aliens_destroyed += 1

                if bullet in bullets:
                    bullets.remove(bullet)

                if alien_pos in aliens:
                    aliens.remove(alien_pos)

                break

    # -------------------------
    # Draw ship
    # -------------------------
    screen.blit(ship, ship_rect)

    # -------------------------
    # Draw bullets
    # -------------------------
    for bullet in bullets:
        pygame.draw.rect(
            screen,
            BULLET_COLOR,
            bullet
        )

    # -------------------------
    # Draw aliens
    # -------------------------
    for alien_pos in aliens:
        screen.blit(alien, alien_pos)

    # -------------------------
    # Scoreboard
    # -------------------------
    score_text = font.render(
        f"Score: {aliens_destroyed}",
        True,
        TEXT_COLOR
    )

    lives_text = font.render(
        f"Lives: {max_ship_hits - ship_hits}",
        True,
        TEXT_COLOR
    )

    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (20, 70))

    # -------------------------
    # Win condition
    # -------------------------
    if len(aliens) == 0:

        screen.fill(BG_COLOR)

        win_text = font.render(
            "YOU WIN! Press P to Play Again",
            True,
            (0, 150, 0)
        )

        win_rect = win_text.get_rect(
            center=(SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2)
        )

        screen.blit(win_text, win_rect)

        pygame.display.flip()
        pygame.time.wait(3000)

        game_active = False

    # -------------------------
    # Game over condition
    # -------------------------
    if ship_hits >= max_ship_hits:

        screen.fill(BG_COLOR)

        game_over_text = font.render(
            "GAME OVER! Press P to Play Again",
            True,
            (200, 0, 0)
        )

        game_over_rect = game_over_text.get_rect(
            center=(SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2)
        )

        screen.blit(
            game_over_text,
            game_over_rect
        )

        pygame.display.flip()
        pygame.time.wait(3000)

        game_active = False

    pygame.display.flip()
    clock.tick(60)