import pygame
pygame.init()
screen = pygame.display.set_mode((400,500))
#for background
screen.fill((255,255,255)) #for white
color = (45,0,0)
pygame.draw.circle(screen,color,(300,300),50)
pygame.draw.circle(screen,color,(100,100),70,12)
pygame.display.update() #update anf flip same.

done= False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
pygame.QUIT()