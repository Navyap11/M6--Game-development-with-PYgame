#Let's begin with pygames
#Question- display the pygame surface with caption "This is my pic". and put your img around the centre of the surface
import pygame
pygame.init()
display=pygame.display.set_mode((800,600))
pygame.display.set_caption("This is my pic")
my_img= pygame.transform.scale(pygame.image.load("Toffee.jpg"), (300,300))
display.blit(my_img, (265, 150))
text_above=pygame.font.Font(None,36).render("This is me and my dog, Toffee <3", True, pygame.Color("white"))
display.blit(text_above, (235, 75))
pygame.display.flip()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False