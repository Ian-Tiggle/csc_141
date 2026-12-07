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
BG_COLOR = (0, 0, 0)
TEXT_COLOR = (0, 0, 0)
BULLET_COLOR = (100, 100, 100)
# -----------------------------
# Images
# -----------------------------
ship = pygame.image.load(
    "C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/Star-Lord Deluxe Avatar.bmp"
)
ship = pygame.transform.scale(ship, (200, 200))

alien = pygame.image.load(
    "C:/csc_141/assignments/12_a_ship_that_fires_bullets/images/bgufo.png"
)
alien = pygame.transform.scale(alien, (100, 100))

ship_rect = ship.get_rect()
ship_rect.midleft = screen.get_rect().midleft

# -----------------------------
# Font
# -----------------------------
font = pygame.font.SysFont(None, 48)

# -----------------------------
# Difficulty Buttons
# -----------------------------
easy_button = pygame.Rect(350, 450, 140, 60)
medium_button = pygame.Rect(530, 450, 140, 60)
hard_button = pygame.Rect(710, 450, 140, 60)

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

difficulty = "Medium"

alien_speed = 1
ship_speed = 5
bullet_speed = 10

# -----------------------------
# Bullets
# -----------------------------
bullets = []

bullet_width = 15
bullet_height = 4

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
    aliens.clear()

    for y in range(50, SCREEN_HEIGHT - 50, 70):
        for x in range(800, SCREEN_WIDTH - 50, 80):
            aliens.append([x, y])


def set_difficulty(level):
    global difficulty
    global alien_speed
    global ship_speed
    global bullet_speed

    difficulty = level

    if level == "Easy":
        alien_speed = 0.5
        ship_speed = 7
        bullet_speed = 14

    elif level == "Medium":
        alien_speed = 1
        ship_speed = 5
        bullet_speed = 10

    elif level == "Hard":
        alien_speed = 2
        ship_speed = 3
        bullet_speed = 7


def start_game():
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

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if not game_active:

                if easy_button.collidepoint(event.pos):
                    set_difficulty("Easy")
                    start_game()

                elif medium_button.collidepoint(event.pos):
                    set_difficulty("Medium")
                    start_game()

                elif hard_button.collidepoint(event.pos):
                    set_difficulty("Hard")
                    start_game()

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
            "Choose Difficulty",
            True,
            TEXT_COLOR
        )

        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2,
                    SCREEN_HEIGHT // 2 - 120)
        )

        screen.blit(title, title_rect)

        pygame.draw.rect(
            screen,
            (0, 180, 0),
            easy_button
        )

        pygame.draw.rect(
            screen,
            (255, 180, 0),
            medium_button
        )

        pygame.draw.rect(
            screen,
            (180, 0, 0),
            hard_button
        )

        easy_text = font.render(
            "Easy",
            True,
            (255, 255, 255)
        )

        medium_text = font.render(
            "Medium",
            True,
            (255, 255, 255)
        )

        hard_text = font.render(
            "Hard",
            True,
            (255, 255, 255)
        )

        screen.blit(
            easy_text,
            easy_text.get_rect(
                center=easy_button.center
            )
        )

        screen.blit(
            medium_text,
            medium_text.get_rect(
                center=medium_button.center
            )
        )

        screen.blit(
            hard_text,
            hard_text.get_rect(
                center=hard_button.center
            )
        )

        pygame.display.flip()
        clock.tick(60)
        continue

    # -------------------------
    # Move ship
    # -------------------------
    if moving_up and ship_rect.top > 0:
        ship_rect.y -= ship_speed

    if moving_down and ship_rect.bottom < SCREEN_HEIGHT:
        ship_rect.y += ship_speed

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

        alien_pos[0] -= alien_speed

        alien_rect = alien.get_rect()
        alien_rect.x = alien_pos[0]
        alien_rect.y = alien_pos[1]

        if alien_rect.colliderect(ship_rect):

            ship_hits += 1
            aliens.remove(alien_pos)

        elif alien_rect.right < 0:

            ship_hits += 1
            aliens.remove(alien_pos)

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

    difficulty_text = font.render(
        f"Difficulty: {difficulty}",
        True,
        TEXT_COLOR
    )

    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (20, 70))
    screen.blit(difficulty_text, (20, 120))

    # -------------------------
    # Win condition
    # -------------------------
    if len(aliens) == 0:

        screen.fill(BG_COLOR)

        win_text = font.render(
            "YOU WIN!",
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
    # Game Over
    # -------------------------
    if ship_hits >= max_ship_hits:

        screen.fill(BG_COLOR)

        game_over_text = font.render(
            "GAME OVER!",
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