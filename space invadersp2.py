import pygame
import random
import math

def calculate_distance_between_sprites(sprite1_x, sprite1_y, sprite2_x, sprite2_y):
    dist = math.sqrt((sprite1_x - sprite2_x) ** 2 + (sprite1_y - sprite2_y) ** 2)
    dist = round(dist)
    return dist

pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders Game")

rocket = pygame.transform.scale(pygame.image.load("rocket-image.jpg"), (40, 50))
rocket_x = 250
ROCKET_Y = 530

bullet = pygame.transform.scale(pygame.image.load("bullet-pic.png"), (10, 15))
bullet_x = 0
bullet_y = 0
is_bullet_firing = False

score = 0
is_game_over = False
game_over = pygame.font.Font(None, 50).render("GAME OVER!", True, pygame.Color("red"))

alien_image = pygame.transform.scale(pygame.image.load("alien-pic.png"), (50, 40))
ufo_image = pygame.transform.scale(pygame.image.load("ufo-pic.png"), (50, 40))

background = pygame.transform.scale(pygame.image.load("Space_bg.jpg"), (800, 600))

pygame.mixer.init()
pygame.mixer.music.load("Avengers.mp3")
pygame.mixer.music.play(-1)

enemies = []
for i in range(7):
    enemy_type = alien_image if i < 4 else ufo_image
    enemy_x = random.randint(0, 750)
    enemy_y = random.randint(0, 200)
    enemies.append({"image": enemy_type, "x": enemy_x, "y": enemy_y, "speed": random.randint(2, 4)})

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet_x = rocket_x + 14
                bullet_y = ROCKET_Y - 12
                is_bullet_firing = True

    if is_bullet_firing:
        bullet_y -= 4

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        rocket_x += 5
    if keys[pygame.K_LEFT]:
        rocket_x -= 5

    for enemy in enemies:
        enemy["y"] += enemy["speed"]
        if enemy["y"] >= 600:
            enemy["y"] = 0
            enemy["x"] = random.randint(0, 750)

        if calculate_distance_between_sprites(bullet_x, bullet_y, enemy["x"], enemy["y"]) <= 30:
            score += 1
            enemy["y"] = 0
            enemy["x"] = random.randint(0, 750)
            is_bullet_firing = False
            bullet_x = -200
            bullet_y = 0

        if calculate_distance_between_sprites(rocket_x, ROCKET_Y, enemy["x"], enemy["y"]) <= 30:
            is_game_over = True

    window.blit(background, (0, 0))

    if is_game_over:
        window.blit(game_over, (300, 280))
    else:
        window.blit(rocket, (rocket_x, ROCKET_Y))
        if is_bullet_firing:
            window.blit(bullet, (bullet_x, bullet_y))
        for enemy in enemies:
            window.blit(enemy["image"], (enemy["x"], enemy["y"]))

    points = pygame.font.Font(None, 26).render(f"Points: {score}", True, pygame.Color("white"))
    window.blit(points, (10, 10))
    pygame.display.flip()
    clock.tick(60)