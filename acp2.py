#question1: display a triangle on pygame surface
import pygame
pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Triangle Example")

# Defining triangle points
point1 = (300, 100) # the top vertex (x=300, y=100)
point2 = (200, 300)# the bottom left vertex
point3 = (400, 300)# the bottom right vertex

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    window.fill((0, 0, 0))
    pygame.draw.polygon(window, (0, 128, 255), [point1, point2, point3])  # Draw blue triangle
    pygame.display.flip()

pygame.quit()

#question2: make the rectangle change to random color when space key is pressed (OPTIONAL)
