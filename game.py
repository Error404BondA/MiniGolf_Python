

import pygame
from setup import Ball
import math
import time

balls=[]

pygame.init()
screen = pygame.display.set_mode()
pygame.display.toggle_fullscreen()
capt = pygame.display.set_caption("MiniGolf!")
smallfont = pygame.font.SysFont("Corbel",45)
text1 = smallfont.render("< Play >",True, (255,255,255))
text2 = smallfont.render("< Close >",True,(255,255,255))


Strokes=0
Strokes_font=pygame.font.SysFont("Corbel",40)


def game(ball,screen2,balls,event,count,hole):

    global Strokes
    
    v = 1
    theta = v/150
    cos = math.cos(theta)
    sin = math.sin(theta)
    ph = ball.x+150
    pk = ball.y
    count2 = 0



    while((event.type == pygame.KEYDOWN) and (event.key == pygame.K_d)):
        if(count2 == 0):

            ph -= v*sin
            pk += v*cos
            plot(ball, screen2, hole,Strokes, lineplot=True, h=ph, k=pk,colour = "W")
            theta += v/150
            cos = math.cos(theta)
            sin = math.sin(theta)

            for event1 in pygame.event.get():

                if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_d):

                    count2 += 1
                    endph = ph
                    endpk = pk
                    plot(ball, screen2, hole, Strokes, lineplot=True, h=endph, k=endpk,colour = "W")
                    
                    if(endph>ball.x and endpk>ball.y):
                        tanendtheta = (endpk - ball.y)/(endph - ball.x)
                        case = 1

                    elif(endph<ball.x and endpk>ball.y):
                        tanendtheta = (endpk - ball.y)/(ball.x - endph)
                        case = 2

                    elif(endph<ball.x and endpk<ball.y):
                        tanendtheta = (ball.y - endpk)/(ball.x - endph)
                        case = 3

                    else:
                        tanendtheta = (ball.y - endpk)/(endph - ball.x)
                        case = 4
                    break

                if(event1.type == pygame.QUIT):
                    pygame.quit()
                    break

        elif(count2 == 1):
            for event1 in pygame.event.get():

                if event1.type == pygame.MOUSEBUTTONDOWN:

                    if(count % 2 == 0):  # => count = 0,2,4,6,8....
                        t1 = time.time()
                        count += 1
                    else:
                        # => count = 1,3,5,7,.....
                        t2 = time.time()
                        
                        
                        Strokes+=1
                        
                        

                        T = t2 - t1
                        u, a = Ball.move(T)
                        i = 0
                        
                        sinendtheta = (tanendtheta) / (1+(tanendtheta)**2)**(1/2)
                        cosendtheta = (1)/(1+(tanendtheta)**2)**(1/2)
                        uy = u*(sinendtheta)
                        ux = u*(cosendtheta)
                        ax = a*cosendtheta
                        ay = a*sinendtheta

                        

                        while(u > 0):
                            if(ball.colliderect(Ob1)):
                                if(ball.x - ux < 500):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.x + ux > 580):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y - uy < 390):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y + uy > 690):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2


                            elif(ball.colliderect(Ob2)):
                                if(ball.x - ux < 700):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.x + ux > 1000):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y - uy < 100):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y + uy > 180):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2

                            
                            elif(ball.colliderect(Ob3)):
                                if(ball.x - ux < 800):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.x + ux > 880):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y - uy < 750):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y + uy > 1050):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2


                            elif(ball.colliderect(Ob4)):
                                if(ball.x - ux < 1200):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.x + ux > 1500):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y - uy < 450):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                if(ball.y + uy > 750):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2

                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2

                                    else:
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    
                            elif(ball.colliderect(lower)):
                                uy = (-u)*sinendtheta
                                ay = (-a)*sinendtheta
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2

                                else:
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                            elif(ball.colliderect(upper)):
                                uy = (-u)*sinendtheta
                                ay = (-a)*sinendtheta
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2

                                else:
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                            

                            elif(ball.colliderect(right)):
                                ux = (-u)*cosendtheta
                                ax = (-a)*cosendtheta
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2

                                else:
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                            elif(ball.colliderect(left)):
                                ux = (-u)*cosendtheta
                                ax = (-a)*cosendtheta
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2

                                else:
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                            
                            else:
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2

                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2

                                else:
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2

                            plot(ball, screen2, hole, Strokes, lineplot=False,h=endph, k=endpk, colour = "W")

                            i += u - a/2
                            d=math.sqrt((ball.x-hole.x)**2+(ball.y-hole.y)**2)
    
                            if ball.colliderect(hole):
                                
                                balls.clear()
                                break
                            u -= a

                        

                        count += 1
                        count2 += 1

                if(event1.type == pygame.QUIT):
                    pygame.quit()
                    break
        else:
            break


    while((event.type == pygame.KEYDOWN) and (event.key == pygame.K_a)):

        if(count2 == 0):

            ph -= v*sin
            pk -= v*cos
            plot(ball, screen2, hole, Strokes, lineplot=True, h=ph, k=pk,colour = "W")
            theta += v/150
            cos = math.cos(theta)
            sin = math.sin(theta)
            
            for event1 in pygame.event.get():

                if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_a):

                    count2 += 1
                    endph = ph
                    endpk = pk
                    plot(ball, screen2, hole, Strokes, lineplot=True,h=endph, k=endpk, colour = "W")

                    if(endph > ball.x and endpk < ball.y):
                        tanendtheta = (ball.y - endpk)/(endph - ball.x)
                        case = 1

                    elif(endph < ball.x and endpk < ball.y):
                        tanendtheta = (ball.y - endpk)/(ball.x - endph)
                        case = 2

                    elif(endph < ball.x and endpk > ball.y):
                        tanendtheta = (endpk - ball.y)/(ball.x - endph)
                        case = 3

                    else:
                        tanendtheta = (endpk - ball.y)/(endph - ball.x)
                        case = 4
                    break

                if(event1.type == pygame.QUIT):
                    pygame.quit()
                    break

        elif(count2 == 1):

            for event1 in pygame.event.get():

                if event1.type == pygame.MOUSEBUTTONDOWN:

                    if(count % 2 == 0):  # => count = 0,2,4,6,8....
                        t1 = time.time()
                        count += 1

                    else:
                        # => count = 1,3,5,7,.....
                        t2 = time.time()
                        T = t2 - t1
                        
                        Strokes+=1
                        

                        u, a = Ball.move(T)
                        i = 0

                        sinendtheta = (tanendtheta) / (1+(tanendtheta)**2)**(1/2)
                        cosendtheta = (1) / (1+(tanendtheta)**2)**(1/2)
                        ux = u*cosendtheta
                        uy = u*sinendtheta
                        ax = a*cosendtheta
                        ay = a*sinendtheta

                        '''
                        Ob1 = pygame.Rect(500, 390, 80, 300)
                        Ob2 = pygame.Rect(750, 100, 300, 80)
                        Ob3 = pygame.Rect(800, 750, 80, 300)
                        Ob4 = pygame.Rect(1200, 450,300, 300)
                        '''

                        while(u > 0):

                            if(ball.colliderect(Ob1)):
                                if(ball.x - ux < 500):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.x + ux >= 580):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y - uy <= 390):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y + uy >= 690):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                            
                            elif(ball.colliderect(Ob2)):
                                if(ball.x - ux < 750):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.x + ux >= 1050):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y - uy <= 100):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y + uy >= 180):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                            elif(ball.colliderect(Ob3)):
                                if(ball.x - ux < 800):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.x + ux >= 880):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y - uy <= 750):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y + uy >= 1050):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                
                            elif(ball.colliderect(Ob4)):
                                if(ball.x - ux < 1200):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.x + ux >= 1500):
                                    ux = (-u)*cosendtheta
                                    ax = (-a)*cosendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y - uy <= 450):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2
                                if(ball.y + uy >= 750):
                                    uy = (-u)*sinendtheta
                                    ay = (-a)*sinendtheta
                                    if(case == 1):
                                        ball.x += ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 2):
                                        ball.x -= ux - ax/2
                                        ball.y -= uy - ay/2
                                    elif(case == 3):
                                        ball.x -= ux - ax/2
                                        ball.y += uy - ay/2
                                    else:
                                        ball.x += ux - ax/2
                                        ball.y += uy - ay/2

                            elif(ball.colliderect(lower)):
                                uy = (-u)*sinendtheta
                                ay = (-a)*sinendtheta
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2
                                else:
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                            elif(ball.colliderect(upper)):
                                uy = (-u)*sinendtheta
                                ay = (-a)*sinendtheta
                                
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2
                                else:
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                            elif(ball.colliderect(right)):
                                ux = (-u)*cosendtheta
                                ax = (-a)*cosendtheta
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2
                                else:
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2

                            elif(ball.colliderect(left)):
                                ux = (-u)*cosendtheta
                                ax = (-a)*cosendtheta
                                
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2
                                else:
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2
                            else:
                                if(case == 1):
                                    ball.x += ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 2):
                                    ball.x -= ux - ax/2
                                    ball.y -= uy - ay/2
                                elif(case == 3):
                                    ball.x -= ux - ax/2
                                    ball.y += uy - ay/2
                                else:
                                    ball.x += ux - ax/2
                                    ball.y += uy - ay/2
                            
                            
                                                        
                                                        
                            plot(ball, screen2, hole, Strokes, lineplot=False,h=endph, k=endpk,colour = "W")
                            

                            i += u - a/2
                            k=math.sqrt((ball.x-hole.x)**2+(ball.y-hole.y)**2)

                            

                            if ball.colliderect(hole):


                                balls.clear()
                                break


                                
                                    

                            u -= a
                        
                        
                        
                        
                        count += 1
                        count2 += 1
                    

                if(event1.type == pygame.QUIT):
                    pygame.quit()
                    break
        else:
            break




def plot(ball, screen2, hole, Strokes, lineplot, h , k, colour):

    pygame.draw.rect(screen2, (0, 175, 0), [0, 0, 1920, 1080])

    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 10, 1030])  # Left
    
    pygame.draw.rect(screen2, (0, 0, 0), [30, 1050, 1870, 10])  # lower
    
    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 1860, 10])  # Upper
    
    pygame.draw.rect(screen2, (0, 0, 0), [1890, 30, 10, 1020])  # Right

    

    stroke_text=Strokes_font.render("Strokes : "+str(Strokes),True,(255,255,255))            #NUMBER OF STROKES
    screen2.blit(stroke_text,(880,0))

    

    if(colour == "R"):
        text3 = smallfont.render("X", True, (255, 0 , 0))
        screen2.blit(text3,(1880,0))
    if(colour == "W"):
        text3 = smallfont.render("X", True, (255,255,255))
        screen2.blit(text3,(1880,0))
    
    

    #obstacles for hole 1
    pygame.draw.rect(screen2,(0,0,0),(500,390,80,300))

    pygame.draw.rect(screen2,(0,0,0),(750,100,300,80))
    
    pygame.draw.rect(screen2,(0,0,0),(800,750,80,300))

    pygame.draw.rect(screen2,(0,0,0),(1200,450,300,300))



    #screen2.blit(flag,(1740,570))
    pygame.draw.circle(screen2,(0,0,0),(hole.x+(6/math.sqrt(2)),hole.y+(6/math.sqrt(2))),20)


    
    pygame.draw.circle(screen2,Ball.colour(),(ball.x+(1/math.sqrt(2)),ball.y+(1/math.sqrt(2))),Ball.radius())
    pygame.draw.circle(screen2, (0, 0, 0), (1770, 540), 20)

    pygame.draw.circle(screen2,(0,0,0),(1770,540),20)


    if(lineplot == True) and len(balls)==1:
        line =  pygame.draw.line(screen2, (255, 255, 255),(ball.x+(4/(math.sqrt(2))), ball.y+(4/(math.sqrt(2)))), (h+(4/math.sqrt(2)),k+(4/math.sqrt(2))))

    
    pygame.display.update()





def play():
    screen2 = pygame.display.set_mode()

    pygame.display.toggle_fullscreen()

    pygame.display.set_caption("MiniGolf!")

    done = False

    ball = pygame.Rect(150-(4/math.sqrt(2)), 540-(4/math.sqrt(2)), 4,4)
    balls.append(ball)


    hole=pygame.Rect(1770-(6/math.sqrt(2)),540-(6/math.sqrt(2)),6,6)

    global left,lower,upper,right
    left = pygame.Rect(30, 30, 10, 1030)
    lower = pygame.Rect(30, 1050, 1870, 10)
    upper = pygame.Rect(30, 30, 1860, 10)
    right = pygame.Rect(1890, 30, 10, 1020)

    global Ob1,Ob2,Ob3,Ob4
    Ob1=pygame.Rect(500,390,80,300)
    Ob2=pygame.Rect(750,100,300,80)
    Ob3=pygame.Rect(800,750,80,300)
    Ob4=pygame.Rect(1200,450,300,300)

    
    count1 = 0
    count = 0
   
    while not done:
        
        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():

            count3 = 0
            if(count1 == 0):

                ab = ball.x+150
                
                plot(ball, screen2,hole, Strokes, lineplot = False, h = ab, k = ball.y,colour = "W")

                if event.type == pygame.MOUSEBUTTONDOWN:
                    count1 += 1
            else:
                if(count3 == 0):

                    ab = ball.x+150
                    plot(ball,screen2,hole, Strokes, lineplot = True,h =ab , k = ball.y, colour = "W")
                    count3 += 1
                
                    game(ball,screen2,balls,event,count,hole)
                    
            
            if(event.type == pygame.MOUSEBUTTONDOWN):
                if(1880<=mouse[0]<=1920 and 0<=mouse[1]<=40):
                    done = True
            
            if(event.type == pygame.QUIT):
                done = True
        if(1880<=mouse[0]<=1920 and 0<=mouse[1]<=40):
            plot(ball,screen2,hole,Strokes,lineplot = False, h = 0, k = 0, colour = "R")
       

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


