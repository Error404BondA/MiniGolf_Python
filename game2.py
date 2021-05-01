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

def game(ball,screen2,balls,event,count,hole):
    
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
            plot(ball, screen2, lineplot=True, h=ph, k=pk)
            theta += v/150
            cos = math.cos(theta)
            sin = math.sin(theta)

            for event1 in pygame.event.get():

                if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_d):

                    count2 += 1
                    endph = ph
                    endpk = pk
                    plot(ball, screen2, lineplot=True, h=endph, k=endpk)
                    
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
                        T = t2 - t1
                        u, a = Ball.move(T)
                        i = 0

                        sinendtheta = (tanendtheta) / (1+(tanendtheta)**2)**(1/2)
                        cosendtheta = (1)/(1+(tanendtheta)**2)**(1/2)

                        while(u > 0):

                            if(case == 1):
                                ball.x += (u-(a/2))*(cosendtheta)
                                ball.y += (u-(a/2))*(sinendtheta)

                            elif(case == 2):
                                ball.x -= (u-a/2)*(cosendtheta)
                                ball.y += (u-a/2)*(sinendtheta)

                            elif(case == 3):
                                ball.x -= (u-(a/2))*(cosendtheta)
                                ball.y -= (u-(a/2))*(sinendtheta)

                            else:
                                ball.x += (u-(a/2))*(cosendtheta)
                                ball.y -= (u-(a/2))*(sinendtheta)

                            plot(ball, screen2, lineplot=False,h=endph, k=endpk)

                            i += u - a/2

                            if ball.x-5 > hole.x-10:
                                if ball.x+5 < hole.x-10:
                                    balls.remove(ball)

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
            plot(ball, screen2, lineplot=True, h=ph, k=pk)
            theta += v/150
            cos = math.cos(theta)
            sin = math.sin(theta)
            
            for event1 in pygame.event.get():

                if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_a):

                    count2 += 1
                    endph = ph
                    endpk = pk
                    plot(ball, screen2, lineplot=True,h=endph, k=endpk)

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
                        u, a = Ball.move(T)
                        i = 0

                        sinendtheta = (tanendtheta) / (1+(tanendtheta)**2)**(1/2)
                        cosendtheta = (1) / (1+(tanendtheta)**2)**(1/2)

                        while(u > 0):

                            if(case == 1):
                                ball.x += (u-(a/2))*(cosendtheta)
                                ball.y -= (u-(a/2))*(sinendtheta)
                            elif(case == 2):
                                ball.x -= (u-(a/2))*(cosendtheta)
                                ball.y -= (u-(a/2))*(sinendtheta)
                            elif(case == 3):
                                ball.x -= (u-(a/2))*(cosendtheta)
                                ball.y += (u-(a/2))*(sinendtheta)
                            else:
                                ball.x += (u-(a/2))*(cosendtheta)
                                ball.y += (u-(a/2))*(sinendtheta)

                            plot(ball, screen2, lineplot=False,h=endph, k=endpk)

                            i += u - a/2

                            if ball.x-5 > hole.x-10:
                                if ball.x+5 < hole.x-10:
                                    balls.remove(ball)

                            u -= a

                        count += 1
                        count2 += 1

                if(event1.type == pygame.QUIT):
                    pygame.quit()
                    break
        else:
            break

def plot(ball, screen2, lineplot, h , k):
    pygame.draw.rect(screen2, (0, 175, 0), [0, 0, 1920, 1080])

    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 10, 1030])  # Right
    pygame.draw.rect(screen2, (0, 0, 0), [30, 1050, 1870, 10])  # lower
    pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 1860, 10])  # Upper
    pygame.draw.rect(screen2, (0, 0, 0), [1890, 30, 10, 1020])  # Left

    pygame.draw.circle(screen2,Ball.colour(),(ball.x,ball.y),Ball.radius())

    if(lineplot == True):
        line =  pygame.draw.line(screen2, (255, 255, 255),(ball.x, ball.y), (h,k))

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
    
    
    count1 = 0
    count = 0
   
    while not done:
        
        
        for event in pygame.event.get():

            count3 = 0
            if(count1 == 0):

                ab = ball.x+150
                plot(ball, screen2, lineplot = False, h = ab, k = ball.y)

                if event.type == pygame.MOUSEBUTTONDOWN:
                    count1 += 1
            else:
                if(count3 == 0):

                    ab = ball.x+150
                    plot(ball,screen,lineplot = True,h =ab , k = ball.y)
                    count3 += 1
                
<<<<<<< HEAD:game1.py
                    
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
                        plot(ball,screen2,lineplot = True,h = ph, k = pk)
                        theta += v/150
                        cos = math.cos(theta)
                        sin = math.sin(theta)
                        for event1 in pygame.event.get():
                            if(event1.type == pygame.KEYDOWN and event.key == pygame.K_d):
                                count2 += 1
                                endph = ph
                                endpk = pk
                                plot(ball, screen2, lineplot=True,h=endph, k=endpk)
                                endtheta = math.atan((endpk - ball.y)/(endph-ball.x))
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
                                    t2 = time.time()  # => count = 1,3,5,7,.....
                                    T = t2 - t1
                                    u, a = Ball.move(T)
                                    i = 0

                                    while(u > 0):

                                        ball.x += (u-(a/2))*(math.cos(endtheta))
                                        ball.y += (u-(a/2))*(math.sin(endtheta))
                                        plot(ball, screen2, lineplot=False, h=endph, k=endpk)
                                        i += u - a/2
                                        if ball.x-5 > hole.x-10:
                                            if ball.x+5 < hole.x-10:
                                                balls.remove(ball)

                                        u -= a

                                    count += 1
                                    count2+=1
                            if(event1.type == pygame.QUIT):
                                pygame.quit()
                                break
                    else:
                        break
                while((event.type == pygame.KEYDOWN) and (event.key == pygame.K_a)):
                    if(count2 == 0):
                        ph -= v*sin
                        pk -= v*cos
                        plot(ball, screen2, lineplot=True, h=ph, k=pk)
                        theta += v/150
                        cos = math.cos(theta)
                        sin = math.sin(theta)
                        for event1 in pygame.event.get():
                            if(event1.type == pygame.KEYDOWN and event.key == pygame.K_a):
                                count2 += 1
                                endph = ph
                                endpk = pk
                                plot(ball, screen2, lineplot=True,h=endph, k=endpk)
                                endtheta = math.atan((endpk-ball.y)/(endph-ball.x))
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
                                    u, a = Ball.move(T)
                                    i = 0

                                    while(u > 0):

                                        ball.x += (u-(a/2))*(math.cos(endtheta))
                                        ball.y += (u-(a/2))*(math.sin(endtheta))
                                        plot(ball, screen2, lineplot=False,h=endph, k=endpk)
                                        i += u - a/2
                                        if ball.x-5 > hole.x-10:
                                            if ball.x+5 < hole.x-10:
                                                balls.remove(ball)

<<<<<<< HEAD
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(count%2 == 0): # => count = 0,2,4,6,8....
                    t1 = time.time()
                    count += 1
                else:
                    t2 = time.time() # => count = 1,3,5,7,.....
                    T = t2 - t1
                    u,a=Ball.move(T)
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
=======
                                        u -= a
>>>>>>> b97153afe9f4fa2a216cf702c7d8ca17a276a2cd

                                    count += 1
                                    count2 += 1
                            if(event1.type == pygame.QUIT):
                                pygame.quit()
                                break
                    else:
                        break
=======
                    game(ball,screen2,balls,event,count,hole)
                
>>>>>>> 77408de5dab19ea7402cc03a0b2e36e896a41cd2:game.py
               
            if(event.type == pygame.QUIT):
                done = True
       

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
