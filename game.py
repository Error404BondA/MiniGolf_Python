import pygame
from setup import Ball
import time
pygame.init()
screen = pygame.display.set_mode()
pygame.display.toggle_fullscreen()
capt = pygame.display.set_caption("MiniGolf!")
smallfont = pygame.font.SysFont("Corbel",45)
text1 = smallfont.render("< Play >",True, (255,255,255))
text2 = smallfont.render("< Close >",True,(255,255,255))

def plot(ball,screen2):
    pygame.draw.rect(screen2, (0, 175, 0), [0, 0, 1920, 1080])
    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 10, 1027])  # Right
    pygame.draw.rect(screen2, (0, 0, 0), [30, 1050, 1867, 10])  # lower
    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 1867, 10])  # Upper
    pygame.draw.rect(screen2, (0, 0, 0), [1890, 30, 10, 1027])  # Left
    pygame.draw.circle(screen2,Ball.colour(),(ball.x,ball.y),Ball.radius())
    pygame.display.update()
def play():
    screen2 = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    pygame.display.set_caption("MiniGolf!")
    done = False
    ball = pygame.Rect(960, 540, 20, 20)
    count = 0
   
    while not done:
        for event in pygame.event.get():

            if event.type == pygame.MOUSEBUTTONDOWN:
                if(count == 0 or count%2 == 0):
                    t1 = time.time()
                    count += 1
                else:
                    t2 = time.time()
                    T = t2 - t1
                    u,a = Ball.move(T)
                   
                    while(u>0):
                        i = 0
                        while(i<u):
                            ball.x += 1
                            plot(ball, screen2)
                            i+=1
                        u -= a
                        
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
    mouse = pygame.mouse.get_pos()
    if(900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579):
        text11 = smallfont.render("< Play >", True, (255, 0, 0))
        screen.blit(text11, (900, 530))
    if(895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650):
        text22 = smallfont.render("< Close >", True, (255, 0, 0))
        screen.blit(text22, (895, 590))
                
        if(event.type == pygame.QUIT):
            done = True
    
        
    pygame.display.flip()
