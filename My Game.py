import sys
import math
from random import randint
from pygame import mixer
import pygame
from pygame.locals import *
#* Game init
pygame.init()
pygame.display.set_caption("Space Shooter")
icon = pygame.image.load('Space Shooter game/galaxy.png')
pygame.display.set_icon(icon)
screen = pygame.display.set_mode((800,600))
FPS = pygame.time.Clock()# limiting fps
FPS.tick(60)


#* defining the player
playerimg = pygame.image.load('Space Shooter game/spaceship.png')
change = 0.0
playerx = 370
playery = 500
def player(x,y):
    screen.blit(playerimg,(x,y)) # "drawing" the png  


#* Defining the enemies (list)
enemyc = []
enemyx = []
enemyy = []
enemyimg = []
enemy_number = 6
for i in range(enemy_number):
    enemyc.append(0.1)
    enemyx.append(randint(0,730))
    enemyy.append(randint (0,150))
    enemyimg.append(pygame.image.load('Space Shooter game/art.png'))
    def enemy(x,y,i):
        screen.blit(enemyimg[i],(x,y))



#* Defining the missile
missileimg = pygame.image.load('Space Shooter game/computer.png')
missilex = 0
missiley = 436
state = "Ready" #Like a captain giving orders to both static and continuous parts
def missile(x,y):
    global state
    state = "Fire"
    screen.blit(missileimg,(x,y))

    
#* Defining the collision
def collision(x1,x2,y1,y2):
    if math.sqrt(((x2-x1)*(x2-x1))+(y2-y1)*(y2-y1)) < 30 :
        return True

#* Text and sound 
#? Text
score_value = 0
font = pygame.font.SysFont('arial',20)
def show_score(x,y):
    score = font.render("Score : " + str(score_value),True,(255,255,255))
    screen.blit(score,(x,y))
def ending(x,y):
    screen.fill((255,0,0))
    game_over = font.render("GAME OVER !!",True,(0,0,0))
    screen.blit(game_over,(x,y))
#? Sound
mixer.music.load('Space Shooter game/Main.wav')
mixer.music.set_volume(0.1)
mixer.music.play(-1) #on loop

#* Game loop
while True :
    for event in pygame.event.get(): #STATIC PART (controls)
        if event.type == pygame.KEYDOWN :
            if event.key == pygame.K_SPACE :
                if state is "Ready" :
                    missile_sfx = mixer.Sound( 'Space Shooter game/Shoot.wav')
                    missile_sfx.play()
                    missilex = playerx
                    missile(missilex,missiley)
            if event.key == pygame.K_LEFT :
                change = -0.2
            if event.key == pygame.K_RIGHT :
                change = 0.2
        if event.type == pygame.KEYUP : 
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                change = 0.0
        if event.type == QUIT: #! Quit the game
            pygame.quit()
            sys.exit()
    # CONTINUOUS PART
    screen.fill((0,0,0)) # screen color
    playerx += change
    if playerx <=0 :
        playerx = 0
    if playerx >= 736 :
        playerx = 736
    player(playerx,playery)

    for i in range(enemy_number):
        enemyx[i] += enemyc[i]
        if enemyx[i] <= 0:
           enemyc[i] = 0.1
           enemyy[i] += 20
        if enemyx[i] >= 736 :
           enemyc[i] = -0.1
           enemyy[i] += 20
        enemy(enemyx[i],enemyy[i],i)
        collide = collision(missilex +16,enemyx[i],missiley,enemyy[i])
        if collide :
           collision_sfx = mixer.Sound('Space Shooter game/Collide.wav')
           collision_sfx.set_volume(0.1)
           collision_sfx.play()
           state = "Ready"
           missiley = 436
           enemyx[i] = randint(0,730)
           enemyy[i] = randint(0,150)
           score_value += 1
        if enemyy[i] > 400 :
           enemyy[i] = 2000
           mixer.music.stop()
           ending(340,300)
           ending_sfx = mixer.Sound('Space Shooter game/Gameover.wav')
           ending_sfx.play()
           break

    show_score(10,10)
    if state is "Fire" :
        missiley -= 0.2
        missile(missilex + 16,missiley)
    if missiley <= 0 :
        missiley = 436
        state = "Ready"
    pygame.display.update()