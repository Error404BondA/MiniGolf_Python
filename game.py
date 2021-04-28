import pygame
from setup import Ball
pygame.init()
screen = pygame.display.set_mode()
pygame.display.toggle_fullscreen()
capt = pygame.display.set_caption("MiniGolf!")
smallfont = pygame.font.SysFont("Corbel",45)
text1 = smallfont.render("< Play >",True, (255,255,255))
text2 = smallfont.render("< Close >",True,(255,255,255))

def play():
    screen2 = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    pygame.display.set_caption("MiniGolf!")
    done = False
    while not done:
       
        for event in pygame.event.get():
            pygame.draw.rect(screen2,(0,175,0),[0,0,1920,1080])
            pygame.draw.rect(screen2,(0,0,0),[30,30,10,1027]) #Right
            pygame.draw.rect(screen2,(0,0,0),[30,1050,1867,10]) #lower
            pygame.draw.rect(screen2,(0,0,0),[30,30,1867,10]) #Upper
            pygame.draw.rect(screen2,(0,0,0),[1890,30,10,1027]) #Left
            pygame.draw.circle(screen,Ball.colour(),(960,540),Ball.radius())
            if(event.type == pygame.QUIT):
                done = True
        pygame.display.flip()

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
