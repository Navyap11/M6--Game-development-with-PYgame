#Activity1- Change the direction of moving squares using arrow keys
import pygame
pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Changing direction of moving square")
clock= pygame.time.Clock()
running=True
sq_x=0
sq_y=0
sq_dx=1
sq_dy=0

while running:#while loop runs the frame continiously 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                sq_dx= -1
                sq_dy=0
            if event.key==pygame.K_RIGHT:
                sq_dx= +1
                sq_dy=0
            if event.key==pygame.K_DOWN:
                sq_dy=+1
                sq_dx=0
            if event.key==pygame.K_UP:
                sq_dy=-1
                sq_dx=0
    sq_x = sq_x + sq_dx
    sq_y =sq_y + sq_dy

    window.fill((0,0,0))
    pygame.draw.rect(window, (100,0,40), (sq_x,sq_y,20,20))
    pygame.display.flip()
    clock.tick(60)