import math
import random
import pygame
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 1
ENEMY_SPEED_Y = -5
BULLET_SPEED_Y = 7
COLLISION_DISTANCE = 27

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH , SCREEN_HEIGHT))
clock = pygame.time.Clock()

#BACKGROUND

background = pygame.image.load(r"C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Space Invader Game\space.jpg")
background = pygame.transform.scale(background,(SCREEN_WIDTH,SCREEN_HEIGHT))

#CAPTION & ICON

pygame.display.set_caption("SPACE INVADER!")

#Player

player_img = pygame.image.load(r"C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Space Invader Game\user.jpg")
player_img = pygame.transform.scale(player_img,(64,64))
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

#ENEMY

enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemy_img = pygame.image.load(r"C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Space Invader Game\enemy.jpg")
    enemy_image = pygame.transform.scale(enemy_img,(64,64))

    enemyImg.append(enemy_image)
    enemyX.append(random.randint(0,SCREEN_WIDTH - 64 ))
    enemyY.append(random.randint(ENEMY_START_Y_MIN , ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

#BULLET

bulletImg = pygame.image.load(r"C:\Users\AdminMR\OneDrive - British International School Riyadh\Desktop\Codingal Python Course\Module 5- PYGAME\Space Invader Game\bullet.png")
bulletImg = pygame.transform.scale(bulletImg,(16,24))
bulletX = 0
bulletY = PLAYER_START_Y
bulletX_change = 0
bulletY_change = BULLET_SPEED_Y
bullet_state = "ready"

#SCORE

score_value = 0
FONT = pygame.font.Font("freesansbold.ttf",32)
textX = 10
textY = 10

#GAME OVER TEXT

over_font = pygame.font.Font("freesansbold.ttf",62)

def show_score(x, y):
    score = FONT.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def player(x,y):
    screen.blit(player_img,(x,y))

def enemy(x,y,i):  #i represents the no:of enemies
    screen.blit(enemyImg[i],(x,y))

def fire_bullet(x,y):
    screen.blit(bulletImg, (x, y))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2)   #distance formula!!
    return distance < COLLISION_DISTANCE

#loop

running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

#EVENTS

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
             if event.key == pygame.K_LEFT:
                playerX_change = -3

             if event.key == pygame.K_RIGHT:
                playerX_change = 3

             if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX + 24
                bulletY = playerY
                bullet_state = "fire"

    if event.type == pygame.KEYUP:

        if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
            playerX_change = 0

    #PLAYER MOVEMENT

    playerX += playerX_change
    playerX = max(0,min(playerX,SCREEN_WIDTH-64))

    #enemy movement

    for i in range(num_of_enemies):
        if enemyY[i] > 340:  #game over conidition

            for j in range(num_of_enemies):
                enemyY[j]=2000 #2000 is the limit of repetition
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <=0 or enemyX[i] >= SCREEN_WIDTH - 64:
            enemyX_change[i] *= -1
            enemyY[i] += enemyY_change[i]

        #collasion check

        if isCollision(enemyX[i], enemyY[i],bulletX,bulletY):
            bulletY - PLAYER_START_Y
            bullet_state = "ready"
            score_value += 1
            bulletY = PLAYER_START_Y
        enemyX[i] = random.randint(0, SCREEN_WIDTH-64)
        enemyY[i] = random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX)
        enemy(enemyX[i] , enemyY[i] , i)


    #BULLET MOVEMENT

    if bulletY <= 0:
        bulletY = PLAYER_START_Y
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(bulletX,bulletY)
        bulletY -= bulletY_change

    player(playerX,playerY)
    show_score(textX,textY)
    pygame.display.update()
    clock.tick(60)
