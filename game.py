import pygame
from setup import Ball
pygame.init()
screen = pygame.display.set_mode((800,800))
capt = pygame.display.set_caption("MiniGolf!")
smallfont = pygame.font.SysFont("Corbel",30)
text1 = smallfont.render("< Play >",True, (255,255,255))
text2 = smallfont.render("< Close >",True,(255,255,255))

def play():
    i = 0
    while(i<=10**7):
        i+=1
    screen2 = pygame.display.set_mode((800,800))
    pygame.display.set_caption("MiniGolf!")
    done = False
    while not done:
        for event in pygame.event.get():
            pygame.draw.rect(screen,(0,175,0),[0,0,800,800])
            pygame.draw.circle(screen,Ball.colour(),(400,400),Ball.radius())
            if(event.type == pygame.QUIT):
                done = True
        pygame.display.flip()

done = False
while not done:
    pygame.draw.rect(screen,(0,175,0),[0,0,800,800])
    screen.blit(text1,(350,350))
    screen.blit(text2,(345,400))
    for event in pygame.event.get():
        
        if(event.type == pygame.MOUSEBUTTONDOWN):
            mouse = pygame.mouse.get_pos()
            if(350<=mouse[0]<=399 and 350<=mouse[1]<=399):
                done = True
                play()
            if(345<=mouse[0]<=450 and 400<=mouse[1]<=460):
                done = True
                
        if(event.type == pygame.QUIT):
            done = True
    
        
    pygame.display.flip()