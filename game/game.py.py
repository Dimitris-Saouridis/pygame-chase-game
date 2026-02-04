import pygame
import sys
import random
import math

# ----------------- Αρχικοποίηση -----------------
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Διασκεδαστικό Παιχνίδι")
clock = pygame.time.Clock()

paused = False
WHITE = (255, 255, 255)
RED = (200, 0, 0)

# ----------------- Φόρτωση εικόνων -----------------
coin_img = pygame.image.load("images/coin.png").convert_alpha()
coin_img = pygame.transform.scale(coin_img, (30, 30))

diamond_img = pygame.image.load("images/diamond.png").convert_alpha()
diamond_img = pygame.transform.scale(diamond_img, (35, 35))

rocket_img = pygame.image.load("images/rocket.png").convert_alpha()
rocket_img = pygame.transform.scale(rocket_img, (35, 35))

enemy_imgs = [
    pygame.transform.scale(pygame.image.load("images/enemy1.png").convert_alpha(), (50, 50)),
    pygame.transform.scale(pygame.image.load("images/enemy2.png").convert_alpha(), (50, 50))
]

player_img = pygame.transform.scale(
    pygame.image.load("images/player.png").convert_alpha(), (50, 50)
)

background = pygame.transform.scale(
    pygame.image.load("images/background.png").convert(), (WIDTH, HEIGHT)
)

font = pygame.font.SysFont(None, 48)
button_font = pygame.font.SysFont(None, 36)

author_text = font.render("Dimitris Saouridis", True, WHITE)
author_rect = author_text.get_rect(center=(WIDTH // 2, 30))

restart_text = button_font.render("Restart", True, WHITE)
restart_rect = restart_text.get_rect(topright=(WIDTH - 20, 20))
button_width, button_height = restart_rect.width + 20, restart_rect.height + 10
button_rect = pygame.Rect(WIDTH - button_width - 10, 15, button_width, button_height)

# ----------------- Παίκτης -----------------
player_pos = [WIDTH // 2, HEIGHT // 2]
player_speed = 5

# ----------------- Coins / Diamond -----------------
items = [[random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)] for _ in range(5)]
diamond_pos = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]

# ----------------- Εχθροί (2 μόνο) -----------------
enemies = [[random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)] for _ in range(2)]
enemy_speed = 2

# ----------------- Rocket / Boost -----------------
rocket_pos = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]
rocket_active = True
rocket_cooldown = 0
ROCKET_COOLDOWN_TIME = 300

player_boost = False
boost_timer = 0
BOOST_DURATION = 300

enemy_boost = False
enemy_boost_timer = 0
ENEMY_BOOST_DURATION = 300
ENEMY_BOOST_SPEED = 4

score = 0

# ----------------- Ήχοι -----------------
try:
    collect_sound = pygame.mixer.Sound("sounds/coin_sound.wav")
except:
    collect_sound = None

try:
    pygame.mixer.music.load("sounds/scary_music.wav")
    pygame.mixer.music.play(-1)
except:
    pass

# ----------------- Reset -----------------
def reset_game():
    global player_pos, items, enemies, score
    global player_boost, boost_timer, player_speed
    global enemy_boost, enemy_boost_timer
    global rocket_active, rocket_cooldown, rocket_pos

    player_pos = [WIDTH // 2, HEIGHT // 2]
    items[:] = [[random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)] for _ in range(5)]
    enemies[:] = [[random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)] for _ in range(2)]
    score = 0

    player_boost = False
    boost_timer = 0
    player_speed = 5

    enemy_boost = False
    enemy_boost_timer = 0

    rocket_active = True
    rocket_cooldown = 0
    rocket_pos = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]

# ----------------- Κύριος βρόχος -----------------
running = True
while running:
    screen.blit(background, (0, 0))

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and button_rect.collidepoint(event.pos):
                paused = False
                reset_game()

    # Pause
    if paused:
        pause_text = font.render("PAUSED", True, WHITE)
        screen.blit(pause_text, pause_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
        pygame.display.flip()
        clock.tick(60)
        continue

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]: player_pos[0] += player_speed
    if keys[pygame.K_UP]: player_pos[1] -= player_speed
    if keys[pygame.K_DOWN]: player_pos[1] += player_speed

    player_pos[0] = max(25, min(WIDTH - 25, player_pos[0]))
    player_pos[1] = max(25, min(HEIGHT - 25, player_pos[1]))

    # Coins
    for i in range(len(items)):
        screen.blit(coin_img, (items[i][0] - 15, items[i][1] - 15))
        if math.hypot(player_pos[0] - items[i][0], player_pos[1] - items[i][1]) < 40:
            score += 1
            items[i] = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]
            if collect_sound:
                collect_sound.play()

    # Diamond
    screen.blit(diamond_img, (diamond_pos[0] - 17, diamond_pos[1] - 17))
    if math.hypot(player_pos[0] - diamond_pos[0], player_pos[1] - diamond_pos[1]) < 40:
        score += 10
        diamond_pos = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]

    # Rocket
    if rocket_active:
        screen.blit(rocket_img, (rocket_pos[0] - 17, rocket_pos[1] - 17))

    if rocket_active and math.hypot(player_pos[0] - rocket_pos[0], player_pos[1] - rocket_pos[1]) < 40:
        player_boost = True
        boost_timer = BOOST_DURATION
        player_speed = 8
        rocket_active = False
        rocket_cooldown = ROCKET_COOLDOWN_TIME
        rocket_pos = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]

    # Boost timers
    if player_boost:
        boost_timer -= 1
        if boost_timer <= 0:
            player_boost = False
            player_speed = 5

    if enemy_boost:
        enemy_boost_timer -= 1
        if enemy_boost_timer <= 0:
            enemy_boost = False

    # Enemies
    for idx, enemy in enumerate(enemies):
        screen.blit(enemy_imgs[idx], (enemy[0] - 25, enemy[1] - 25))

        # Target
        if idx == 0:
            target_x, target_y = player_pos
        elif idx == 1 and rocket_active:
            target_x, target_y = rocket_pos
        else:
            target_x, target_y = player_pos

        speed = ENEMY_BOOST_SPEED if idx == 1 and enemy_boost else enemy_speed

        dx = target_x - enemy[0]
        dy = target_y - enemy[1]
        dist = math.hypot(dx, dy)
        if dist != 0:
            enemy[0] += (dx / dist) * speed
            enemy[1] += (dy / dist) * speed

        # Enemy gets rocket
        if idx == 1 and rocket_active:
            if math.hypot(enemy[0] - rocket_pos[0], enemy[1] - rocket_pos[1]) < 40:
                enemy_boost = True
                enemy_boost_timer = ENEMY_BOOST_DURATION
                rocket_active = False
                rocket_cooldown = ROCKET_COOLDOWN_TIME
                rocket_pos = [random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50)]

        # Collision with player
        if math.hypot(enemy[0] - player_pos[0], enemy[1] - player_pos[1]) < 50:
            reset_game()

    # Rocket cooldown
    if not rocket_active:
        rocket_cooldown -= 1
        if rocket_cooldown <= 0:
            rocket_active = True

    # Draw player & UI
    screen.blit(player_img, (player_pos[0] - 25, player_pos[1] - 25))

    pygame.draw.rect(screen, RED, button_rect)
    screen.blit(restart_text, (button_rect.x + 10, button_rect.y + 5))

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(author_text, author_rect)

    pygame.display.flip()
    clock.tick(60)

