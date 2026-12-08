
import pygame
import random

pygame.init()

sprite_colorchange = pygame.USEREVENT + 1
bg_colorchange = pygame.USEREVENT + 2

# Background colors
LIGHT_BLUE = pygame.Color('lightblue')
DARK_GREEN = pygame.Color('darkgreen')
CYAN = pygame.Color('cyan')
BLUE = pygame.Color('blue')

# Sprite colors
RED = pygame.Color('red')
PURPLE = pygame.Color('purple')
GREEN = pygame.Color('green')
PINK = pygame.Color('pink')
WHITE = pygame.Color('white')


class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()

        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        self.rect = self.image.get_rect()

        self.velocity = [
            random.choice([-1, 1]),
            random.choice([-1, 1])
        ]

    def update(self):
        self.rect.move_ip(self.velocity)

        boundary_hit = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        if boundary_hit:
            pygame.event.post(
                pygame.event.Event(sprite_colorchange)
            )

            pygame.event.post(
                pygame.event.Event(bg_colorchange)
            )

    def change_color(self):
        self.image.fill(
            random.choice([RED, PURPLE, GREEN, PINK])
        )


def change_bg_color():
    global bg_color

    bg_color = random.choice(
        [LIGHT_BLUE, DARK_GREEN, CYAN]
    )


all_sprite_list = pygame.sprite.Group()

sp1 = Sprite(WHITE, 20, 30)

sp1.rect.x = random.randint(0, 470)
sp1.rect.y = random.randint(0, 370)

all_sprite_list.add(sp1)

screen = pygame.display.set_mode([500, 400])

pygame.display.set_caption("Boundary Sprite")

bg_color = BLUE

screen.fill(bg_color)

exit = False

clock = pygame.time.Clock()

while not exit:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            exit = True

        elif event.type == sprite_colorchange:
            sp1.change_color()

        elif event.type == bg_colorchange:
            change_bg_color()

    all_sprite_list.update()

    screen.fill(bg_color)

    all_sprite_list.draw(screen)

    pygame.display.flip()

    clock.tick(240)

pygame.quit()
