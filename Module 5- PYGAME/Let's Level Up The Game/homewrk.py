
import pygame
import random

width, height = 500, 400
movement = 5
font_size = 35

pygame.init()

bg_image = pygame.transform.scale(
    pygame.image.load(r"C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Let's Level Up The Game\spacee.jpg"),
    (width, height)
)

font = pygame.font.SysFont("Times New Roman", font_size)

CHANGE_COLOR = pygame.USEREVENT + 1


class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()

        self.image = pygame.Surface([width, height])
        self.color = color
        self.image.fill(color)

        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, width - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, height - self.rect.height), 0)

    def change_color(self, color):
        self.color = color
        self.image.fill(color)


screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("ADD CUSTOM EVENT")

all_sprites = pygame.sprite.Group()

# first sprite
sp1 = Sprite(pygame.Color("purple"), 30, 30)
sp1.rect.x = random.randint(0, width - sp1.rect.width)
sp1.rect.y = random.randint(0, height - sp1.rect.height)
all_sprites.add(sp1)

#second sprite
sp2 = Sprite(pygame.Color("red"), 30, 30)
sp2.rect.x = random.randint(0, width - sp2.rect.width)
sp2.rect.y = random.randint(0, height - sp2.rect.height)
all_sprites.add(sp2)

running = True
clock = pygame.time.Clock()
won = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_x:
            running = False


        if event.type == CHANGE_COLOR:
            sp1.change_color(pygame.Color("green"))
            sp2.change_color(pygame.Color("yellow"))

    if not won:

        keys = pygame.key.get_pressed()

        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * movement
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * movement

        sp1.move(x_change, y_change)

        # Checking collision
        if sp1.rect.colliderect(sp2.rect):

            pygame.event.post(pygame.event.Event(CHANGE_COLOR))
            won = True

    screen.blit(bg_image, (0, 0))

    all_sprites.draw(screen)

    if won:
        text = font.render("YAAYY YOU WON!", True, pygame.Color("white"))
        screen.blit(
            text,
            ((width - text.get_width()) // 2,
             (height - text.get_height()) // 2)
        )

    pygame.display.flip()
    clock.tick(90)

pygame.quit()
