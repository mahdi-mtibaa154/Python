import sys
import math
import random
import pygame
from pygame.locals import *
#* Game init
pygame.init()
pygame.display.set_caption("Space Shooter")
icon = pygame.image.load('galaxy.png')
pygame.display.set_icon(icon)
screen = pygame.display.set_mode((800,600))
FPS = pygame.time.Clock()# limiting fps
FPS.tick(60)


#* defining the player
playerimg = pygame.image.load('spaceship.png')
change = 0.0
playerx = 370
playery = 500
def player(x,y):
    screen.blit(playerimg,(x,y)) # "drawing" the png  


#* Defining the enemy
enemyc = 0.1
enemyx = 370
enemyy = 0
enemyimg = pygame.image.load('art.png')
def enemy(x,y):
    screen.blit(enemyimg,(x,y))


#* Defining the missile
missileimg = pygame.image.load('computer.png')
missilex = 0
missiley = 436
state = "Ready" #Like a captain giving orders to both static and continuous parts
def missile(x,y):
    global state
    state = "Fire"
    screen.blit(missileimg,(x,y))

    
#* Defining the collision
score = 0
def collision(x1,x2,y1,y2):
    if math.sqrt(((x2-x1)*(x2-x1))+(y2-y1)*(y2-y1)) < 30 :
        return True

#* Game loop
while True :
    for event in pygame.event.get(): #STATIC PART
        if event.type == pygame.KEYDOWN :
            if event.key == pygame.K_SPACE :
                if state is "Ready" :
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
    enemyx += enemyc
    if enemyx <= 0:
        enemyc = 0.1
        enemyy += 20
        if enemyy > 436 :
            print("Game Over !!")
            pygame.quit()
            sys.exit()
    if enemyx >= 736 :
        enemyc = -0.1
        enemyy += 20
    player(playerx,playery)
    enemy(enemyx,enemyy)
    if state is "Fire" :
        missiley -= 0.2
        missile(missilex + 16,missiley)
    if missiley <= 0 :
        missiley = 436
        state = "Ready"
    collide = collision(missilex +16,enemyx,missiley,enemyy)
    if collide :
        state = "Ready"
        missiley = 436
        score += 1
        print(score)
    pygame.display.update()