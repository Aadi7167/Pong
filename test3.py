import pygame
from pygame.locals import *
import random
import time
pygame.init()
screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Pong")
player1y = 30
player2y = 30
circlex = 300
circley = 300
d = 1
v = 1
either = [v*-1,v * 1]
clock = pygame.time.Clock()
player1score = 0 
player2score = 0
## Dont judge us for this, we didnt have any other sounds that were free
explosion = pygame.mixer.Sound("C:/Users/kvkir/Downloads/aadi_vote/new explosion.wav")
a = True
def show_text(msg, x, y, color, size):
    fontobj = pygame.font.SysFont("freesans", size)
    msgobj = fontobj.render(msg, False, color)
    screen.blit(msgobj, (x, y))
while a:
    show_text("Pong is a 1972 sports video game developed and published by Atari, Inc. for arcades. It was created by Allan Alcorn as a training exercise assigned to him by Atari co-founder Nolan Bushnell. Bushnell and Atari co-founder Ted Dabney were so surprised by the quality of Alcorn's work that they decided to manufacture the game. Bushnell based the game's concept on an electronic ping-pong game included on the Magnavox Odyssey, the first home video game console; in response, Magnavox later sued Atari for patent infringement.",300,300,(255,255,255),10)
    time.sleep(2000)
    a = False

while True:
    if player1score >= 10:
        exit()
    if player2score >= 10:
        exit()
    clock.tick(200)
    screen.fill((0,0,0))
    show_text(str(f"Player 1: {player1score}"),100,50,"White",20)
    show_text(str(f"Player 2: {player2score}"),450,50,"White",20)
    if circlex <= 20:
        circlex = 300
        circley = 300
        random.shuffle(either)
        player2score += 1
        v = either[1]
    if circlex >= 580:
        circlex = 300
        circley = 300
        random.shuffle(either)
        player1score += 1
        v = either[1]
    if circley  <= 20:
        d = d * -1
        random.shuffle(either)
        v = either[1]
    if circley  >= 580:
        d = d * -1
        random.shuffle(either)
        v = either[1]
    
    
    player1Rect = pygame.Rect(pygame.draw.rect(screen,(255,255,255),(30,player1y,30,100)))
    player2Rect = pygame.Rect(pygame.draw.rect(screen,(255,255,255),(540,player2y,30,100)))
    circleRect = pygame.Rect(pygame.draw.circle(screen,(255,255,255),(circlex,circley),20))

    if player1Rect.colliderect(circleRect):
        v = 1
        
        v += 1
        
        explosion.play()
    if player2Rect.colliderect(circleRect):
        v = -1
        
        v -= 1
        
        explosion.play()

    circley += d
    circlex += v
    
    
    

    key = pygame.key.get_pressed()
    ## Player 1 \/
    if key[K_w]:
        player1y -= 5
        if player1y <= 0:
            player1y = 0 
    if key[K_s]:
        
        player1y += 5
        if player1y >= 500:
            player1y = 500
    ## Player 1 /\
    ## Player 2 \/
    if key[K_UP]:
        player2y -= 5
        if player2y <= 0:
            player2y = 0 
    if key[K_DOWN]:
        
        player2y += 5
        if player2y >= 500:
            player2y = 500  
    ## Player 2 /\

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        
    pygame.display.flip()