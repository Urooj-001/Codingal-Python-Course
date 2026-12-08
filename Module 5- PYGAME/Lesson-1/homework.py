import pygame
pygame.init()
width , height = 1050 , 700
display_surface = pygame.display.set_mode((width,height))
pygame.display.set_caption("Adding Image and Background")
bg_image = pygame.transform.scale(pygame.image.load(r'C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Lesson-1\JJK.jpg').convert(),(width,height))
jjk_ = pygame.transform.scale(pygame.image.load(r'C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Lesson-1\jjk2.jpg').convert_alpha(),(400,500))
jjk_rect = jjk_.get_rect(center=(width//2,height//2-30))

text = pygame.font.Font(None,36).render('Welcome To Jujutsu Kaisen.',True,pygame.Color('white'))
text_rect = text.get_rect(center=(width//2,height//2+110))

def game_loop():
    clock = pygame.time.Clock()
    done = True
    while done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done= False

        display_surface.blit(bg_image, (0, 0))
        display_surface.blit(jjk_, jjk_rect)
        display_surface.blit(text, text_rect)

        pygame.display.flip()

        clock.tick(30)

    pygame.quit()

if __name__ == '__main__':
    game_loop()

    #why did this take FOREVVEERRR OMGAAAAWWDDD