import pygame
pygame.init()
screen = pygame.display.set_mode((400,500))
pygame.display.set_caption("Colour Changing Sprite")
colours = {
    'red': pygame.color('red'),
    'pink': pygame.color('pink'),
    'cyan': pygame.color('cyan'),
    'purple': pygame.color('purple')
}
current_color = colours['white']
x,y=20,20
width , hheight = 40,40  #sprites width height

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    press = pygame.key.get_pressed()
    if press[pygame.K_LEFT]: x-=3
    if press[pygame.K_LEFT]: x+=3
    if press[pygame.K_UP]: y-=3
    if press[pygame.K_DOWN]: y+=3

pygame.QUIT()