import pygame 
pygame.init()
screen = pygame.display.set_mode((400,500))
done = False

#while is used to make the screen stay

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

#to make the changes visible-
    pygame.display.flip()