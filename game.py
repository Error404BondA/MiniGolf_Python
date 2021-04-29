
#Sathya did this
#balcham
import pygame
from setup import Ball
import time

balls=[]

pygame.init()
screen = pygame.display.set_mode()
pygame.display.toggle_fullscreen()
capt = pygame.display.set_caption("MiniGolf!")
smallfont = pygame.font.SysFont("Corbel",45)
text1 = smallfont.render("< Play >",True, (255,255,255))
text2 = smallfont.render("< Close >",True,(255,255,255))

def plot(ball,screen2):
    pygame.draw.rect(screen2, (0, 175, 0), [0, 0, 1920, 1080])
    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 10, 1030])  # Right
    pygame.draw.rect(screen2, (0, 0, 0), [30, 1050, 1870, 10])  # lower
    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 1860, 10])  # Upper
    pygame.draw.rect(screen2, (0, 0, 0), [1890, 30, 10, 1020])  # Left
    pygame.draw.circle(screen2,Ball.colour(),(ball.x,ball.y),Ball.radius())
    pygame.draw.circle(screen2,(0,0,0),(1770,540),20)
    pygame.display.update()

def play():
    screen2 = pygame.display.set_mode()

    pygame.display.toggle_fullscreen()

    pygame.display.set_caption("MiniGolf!")

    done = False

    ball = pygame.Rect(150, 540, 20, 20)
    balls.append(ball)

    hole=pygame.Rect(1750,540,30,30)

    count = 0
   
    while not done:
        for event in pygame.event.get():

            if event.type == pygame.MOUSEBUTTONDOWN:
                if(count%2 == 0): # => count = 0,2,4,6,8....
                    t1 = time.time()
                    count += 1
                else:
                    t2 = time.time() # => count = 1,3,5,7,.....
                    T = t2 - t1
                    Ball.move(T)
                    i = 0
                   
                    while(u>0):
                       
                        ball.x += u//6
                        plot(ball, screen2)
                        i+=u//6
                        if ball.x-5>hole.x-10:
                            if ball.x+5<hole.x-10:
                                balls.remove(ball)

                        u -= a
                        print(balls)
                        
                    count += 1

            if(event.type == pygame.QUIT):
                done = True
        plot(ball,screen2)

done = False
while not done:
   
    pygame.draw.rect(screen,(0,175,0),[0,0,1920,1080])
    screen.blit(text1,(900,530))
    screen.blit(text2,(895,590))
    for event in pygame.event.get():
        mouse = pygame.mouse.get_pos()
        if(900<=mouse[0]<=949 and 530<=mouse[1]<=579):
            if(event.type == pygame.MOUSEBUTTONDOWN):
                done = True
                play()
        if(895<=mouse[0]<=1000 and 590<=mouse[1]<=650):
            if(event.type == pygame.MOUSEBUTTONDOWN):
                done = True
        if(event.type == pygame.QUIT):
            done = True

    mouse = pygame.mouse.get_pos()
    if(900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579):
        text11 = smallfont.render("< Play >", True, (255, 0, 0))
        screen.blit(text11, (900, 530))
    if(895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650):
        text22 = smallfont.render("< Close >", True, (255, 0, 0))
        screen.blit(text22, (895, 590))
        
    pygame.display.flip()