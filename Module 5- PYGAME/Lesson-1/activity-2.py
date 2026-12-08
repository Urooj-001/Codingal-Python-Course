#set_caption-sets the title for ur window

import pygame
pygame.init()
width , height = 500 , 500
display_surface = pygame.display.set_mode((width,height))
pygame.display.set_caption("MY FIRST GAME SCREEN")
bg_image = pygame.transform.scale(pygame.image.load(r'C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Lesson-1\racing track.jpg').convert(),(width,height))
penguin_image = pygame.transform.scale(pygame.image.load(r'C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Lesson-1\MAX.jpg').convert_alpha(),(200,200))
peng_rect = penguin_image.get_rect(center=(width//2,height//2-30))

text = pygame.font.Font(None,36).render('The Flying Dutchman.',True,pygame.Color('white'))
text_rect = text.get_rect(center=(width//2,height//2+110))

def game_loop():
    clock = pygame.time.Clock()
    done = True
    while done:
        for event in pygame.event.get():
            if event == pygame.QUIT:
                done= False

        display_surface.blit(bg_image, (0, 0))
        display_surface.blit(penguin_image, peng_rect)
        display_surface.blit(text, text_rect)

        pygame.display.flip()

        clock.tick(30)

    pygame.quit()

if __name__ == '__main__':
    game_loop()