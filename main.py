#lets begin with Pygames
# ACTIVITY 1 - Create an empty pygame screen
# import pygame
# pygame.init()
# pygame.display.set_mode((800,600))
# pygame.display.set_caption("Let's Begin With Pygames!")
# running=True
# while running:
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             running=False
            
# ACTIVITY 2 - Add background image, penguin image, and text
# import pygame
# pygame.init()
# display=pygame.display.set_mode((800,600))
# pygame.display.set_caption("Let's Begin With Pygames!")
# background_img= pygame.transform.scale(pygame.image.load("pygame-background.png"),(800,600))
# display.blit(background_img, (0,0))
# penguin_img= pygame.transform.scale(pygame.image.load("penguin.png"), (300,300))
# display.blit(penguin_img, (250,150))
# text=pygame.font.Font(None,36).render("Hello World", True, pygame.Color("black"))
# display.blit(text, (300, 100))
# pygame.display.flip()
# running=True
# while running:
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             running=False


## basic game building concept
#Activity 1 - draw a rectectangle, a filled circle, and hollow circle
# import pygame
# pygame.init()
# window=pygame.display.set_mode((800,600))
# pygame.display.set_caption("Let's Begin With Pygames!")
# pygame.draw.circle(window, (255,0,0), (100,200), 50)
# pygame.draw.circle(window, (110,0,110), (400,300), 60, 1)
# pygame.draw.rect(window, (110,100,10), (100,100,200,150))
# pygame.display.flip()
# running=True
# while running:
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             running=False


#Activity 2 - move the rectangle with arrow keys
