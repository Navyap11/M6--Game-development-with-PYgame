#Lesson 1- lets begin with Pygames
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


## Lesson 2- basic game building concept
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


##Activity 2 - move the rectangle with arrow keys
import pygame
pygame.init()
window=pygame.display.set_mode((900,700))
pygame.display.set_caption("Move rectangle with arrow keys")
running=True
rect_x= 100 #innitial x position of rectangle
rect_y= 100

bg_color=(0,0,0)
rect_color=(161,98,106)

alt_bg_color=rect_color
alt_rect_color= bg_color
colors_flipped=False
clock= pygame.time.Clock()
while running:#while loop runs the frame continiously 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

        if event.type== pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                colors_flipped= not colors_flipped
                if colors_flipped:
                    bg_color, rect_color= alt_bg_color, alt_rect_color
                else:
                    bg_color, rect_color= (0,0,0), (161,98,106)
    keys= pygame.key.get_pressed()#keys store the states of each of the keys whether they are pressed or not
    if keys[pygame.K_LEFT]:
        rect_x -=10
    if keys[pygame.K_RIGHT]:
        rect_x+=10
    if keys[pygame.K_UP]:
        rect_y-=10
    if keys[pygame.K_DOWN]:
        rect_y+=10
    window.fill((0,0,0))
    pygame.draw.rect(window, (161,98,106), (rect_x,rect_y,200,150))
    pygame.display.flip()
    clock.tick(60)#Frame rate is 60 fps #used to contol the fps
