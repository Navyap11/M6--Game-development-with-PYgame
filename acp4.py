#question: make the rectangle change to random color per space key pressed
import pygame
import random
pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Rectangle Color Change")
running = True
clock= pygame.time.Clock()

rect_color = (random.randint(0,255),random.randint(0,255),random.randint(0,255))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                rect_color = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
    
    window.fill((0,0,0))
    pygame.draw.rect(window, (rect_color), (300,225,200,150))
    pygame.display.flip()
    clock.tick(60)

