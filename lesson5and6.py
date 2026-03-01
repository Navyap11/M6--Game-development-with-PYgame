#Space invaders game (Part 1 and 2)
import pygame
import random
import math

def calculate_distance_between_sprites(sprite1_x, sprite1_y, sprite2_x, sprite2_y):
    dist= math.sqrt((sprite1_x- sprite2_x)**2 +(sprite1_y - sprite2_y)**2)
    dist= round(dist)

    return dist

pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders Game")


rocket= pygame.transform.scale(pygame.image.load("rocket-image.jpg"),(40,50))
rocket_x= 250
ROCKET_Y= 530

alien= pygame.transform.scale(pygame.image.load("alien-pic.png"),(50,40))
alien_x= random.randint(0,750)
alien_y= 0

bullet= pygame.transform.scale(pygame.image.load("bullet-pic.png"),(10,15))
bullet_x= 0
bullet_y=0
is_bullet_firing= False

ufo= pygame.transform.scale(pygame.image.load("ufo-pic.png"),(50,40))
ufo_x= random.randint(0,750)
ufo_y= 0

score= 0

game_over= pygame.font.Font(None,50).render("GAME OVER!", True, pygame.Color("red"))

is_game_over = False


running=True
clock= pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet_x= rocket_x + 14
                bullet_y= ROCKET_Y -12
                is_bullet_firing= True

    #bullet movement
    if is_bullet_firing == True:
        bullet_y= bullet_y - 4

    #rocket movement
    keys= pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        rocket_x= rocket_x +5
    if keys[pygame.K_LEFT]:
        rocket_x= rocket_x -5
    
    #alien coding
    alien_y= alien_y + 2
    if alien_y>=600:
        alien_x= random.randint(0,750)
        alien_y= 0

    dist_btw_bullet_and_alien= calculate_distance_between_sprites( bullet_x, bullet_y, alien_x, alien_y)

    if dist_btw_bullet_and_alien<=30:
        score= score+1
        alien_y=0
        alien_x= random.randint(0,750)
        is_bullet_firing= False
        bullet_x= -200
        bullet_y= 0

    dist_btw_rocket_and_alien= calculate_distance_between_sprites( rocket_x, ROCKET_Y, alien_x, alien_y)

    if dist_btw_rocket_and_alien<=30:
        is_game_over= True

    #ufo coding
    ufo_y= ufo_y + 3
    if ufo_y>=600:
        ufo_x= random.randint(0,750)
        ufo_y= 0


    dist_btw_bullet_and_ufo= calculate_distance_between_sprites( bullet_x, bullet_y, ufo_x, ufo_y)

    if dist_btw_bullet_and_ufo<=30:
        score= score+1
        ufo_y=0
        ufo_x= random.randint(0,750)
        is_bullet_firing= False
        bullet_x= -200
        bullet_y= 0

    dist_btw_rocket_and_ufo= calculate_distance_between_sprites( rocket_x, ROCKET_Y, ufo_x, ufo_y)

    if dist_btw_rocket_and_ufo<=30:
        is_game_over= True


    window.fill((0,0,0))

    if is_game_over==True:
        window.blit(game_over, (300,280))
    else:
        window.blit(rocket, (rocket_x,ROCKET_Y))
        is_bullet_firing and window.blit(bullet, (bullet_x,bullet_y))
        window.blit(alien, (alien_x,alien_y))
        window.blit(ufo, (ufo_x,ufo_y))
    
    points=pygame.font.Font(None,26).render(f"Points: {score}", True, pygame.Color("white"))
    window.blit(points,  (10, 10))
    pygame.display.flip()
    clock.tick(60)