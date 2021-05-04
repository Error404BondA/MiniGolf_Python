import pygame
from setup import Ball
import math
import time


#v,theta,sin,cos,ph,pk,count,count1,count2,count3,ball,hole,Ob1,Ob2,Ob3,Ob4,screen2,balls,event,event1,Strokes,endph,endpk,lineplot,t1,t2,T

Strokes=0


def hole2(Strokes):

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


    def game(ball,screen3,balls,event,count,hole):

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
                plot(ball, screen3, hole,Strokes, lineplot=True, h=ph, k=pk)
                theta += v/150
                cos = math.cos(theta)
                sin = math.sin(theta)

                for event1 in pygame.event.get():

                    if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_d):

                        count2 += 1
                        endph = ph
                        endpk = pk
                        plot(ball, screen3, hole, Strokes, lineplot=True, h=endph, k=endpk)
                        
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
                                
                                if(ball.colliderect(lower)):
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
                                if(ball.colliderect(upper)):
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
                                

                                if(ball.colliderect(right)):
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
                                if(ball.colliderect(left)):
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
                                
                                if(not ball.colliderect(lower) and not ball.colliderect(upper) and not ball.colliderect(right) and not ball.colliderect(left)):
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

                                plot(ball, screen3, hole, Strokes, lineplot=False,h=endph, k=endpk)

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
                plot(ball, screen3, hole, Strokes, lineplot=True, h=ph, k=pk)
                theta += v/150
                cos = math.cos(theta)
                sin = math.sin(theta)
                
                for event1 in pygame.event.get():

                    if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_a):

                        count2 += 1
                        endph = ph
                        endpk = pk
                        plot(ball, screen3, hole, Strokes, lineplot=True,h=endph, k=endpk)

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

                            while(u > 0):

                                if(ball.colliderect(lower)):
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

                                if(ball.colliderect(upper)):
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

                                if(ball.colliderect(right)):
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

                                if(ball.colliderect(left)):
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
                                if(not ball.colliderect(lower) and not ball.colliderect(upper) and not ball.colliderect(right) and not ball.colliderect(left)):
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
                                
                                
                                                            
                                                            
                                plot(ball, screen3, hole, Strokes, lineplot=False,h=endph, k=endpk)
                                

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




    def plot(ball, screen3, hole, Strokes, lineplot, h , k):

        pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])

        pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left
        
        pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower
        
        pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper
        
        pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right

        

        stroke_text=Strokes_font.render("Strokes : "+str(Strokes),1,(255,255,255))            #NUMBER OF STROKES
        screen3.blit(stroke_text,(880,0))

        Strokes+=1
        
        
        

        #obstacles for hole 2
        pygame.draw.rect(screen3,(0,0,0),(400,450,250,250))

        pygame.draw.rect(screen3,(0,0,0),(900,40,700,480))
        
        pygame.draw.rect(screen3,(0,0,0),(900,570,700,480))

        



        #screen2.blit(flag,(1740,570))
        pygame.draw.circle(screen3,(0,0,0),(hole.x+(6/math.sqrt(2)),hole.y+(6/math.sqrt(2))),20)


        
        pygame.draw.circle(screen3,Ball.colour(),(ball.x+(1/math.sqrt(2)),ball.y+(1/math.sqrt(2))),Ball.radius())
        pygame.draw.circle(screen3, (0, 0, 0), (1770, 540), 20)

        pygame.draw.circle(screen3,(0,0,0),(1770,540),20)


        if(lineplot == True) and len(balls)==1:
            line =  pygame.draw.line(screen3, (255, 255, 255),(ball.x+(4/(math.sqrt(2))), ball.y+(4/(math.sqrt(2)))), (h+(4/math.sqrt(2)),k+(4/math.sqrt(2))))

        
        pygame.display.update()





    def play():
        screen3 = pygame.display.set_mode()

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

        Ob1=pygame.Rect(500,390,80,300)
        Ob2=pygame.Rect(750,100,300,80)
        Ob3=pygame.Rect(800,750,80,300)
        Ob4=pygame.Rect(1200,450,300,300)

        #Strokes=0                                                           #  STROKES
        
        count1 = 0
        count = 0
    
        while not done:
            
            
            for event in pygame.event.get():

                count3 = 0
                if(count1 == 0):

                    ab = ball.x+150
                    
                    plot(ball, screen3,hole, Strokes, lineplot = False, h = ab, k = ball.y)

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        count1 += 1
                else:
                    if(count3 == 0):

                        ab = ball.x+150
                        plot(ball,screen,hole, Strokes, lineplot = True,h =ab , k = ball.y)
                        count3 += 1
                    
                        game(ball,screen3,balls,event,count,hole)
                        
                
                if(event.type == pygame.QUIT):
                    done = True
        

    play()

hole2(Strokes)

