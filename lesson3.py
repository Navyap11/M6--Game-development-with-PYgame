#Lets add sprites
#question- a rectangle moves around the pygame window, and each time, it bounces off an edge, both the bg color and rectangle color changes randomly.
import pygame
import random
pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("rectange color change")
clock= pygame.time.Clock()
rect_x= 100
rect_y= 100
rect_dx=5
rect_dy=5

rect_color= (random.randint(0,255),random.randint(0,255),random.randint(0,255))
bg_color= (random.randint(0,255),random.randint(0,255),random.randint(0,255))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    rect_x +=rect_dx
    rect_y +=rect_dy
    bounced=False

    if rect_x>=600 or rect_x<=0:
        rect_dx= -rect_dx
        bounced=True
    
    if rect_y>=450 or rect_y<=0:
        rect_dy= -rect_dy
        bounced=True

    if bounced:
        rect_color = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
        bg_color =  (random.randint(0,255),random.randint(0,255),random.randint(0,255))

    window.fill((bg_color))
    pygame.draw.rect(window, (rect_color), (rect_x,rect_y,200,150))
    pygame.display.flip()
    clock.tick(60)

    #no homework for lesson nr.3

