import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Add Sprites")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
sprite1 = pygame.Rect(100, 100, 60, 60)
sprite2 = pygame.Rect(400, 300, 60, 60)
speed = 1
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        sprite1.y -= speed
    if keys[pygame.K_DOWN]:
        sprite1.y += speed
    if keys[pygame.K_LEFT]:
        sprite1.x -= speed
    if keys[pygame.K_RIGHT]:
        sprite1.x += speed
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, sprite1)
    pygame.draw.rect(screen, RED, sprite2)
    pygame.display.update()
pygame.quit()
