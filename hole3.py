import pygame
from setup import Ball
import math
import time

'''
For logic Refer - game.py documentation
'''

def hole3():

    balls=[]

    pygame.init()
    screen3 = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    capt = pygame.display.set_caption("MiniGolf!")
    smallfont = pygame.font.SysFont("Corbel",45)
    

    global Strokes
    Strokes=0

    Strokes_font=pygame.font.SysFont("Corbel",40)

    def A(ball,ux,uy,ax,ay,case):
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
        return ball,ux,uy,ax,ay

    def D(ball,ux,uy,ax,ay,case):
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
        return ball,ux,uy,ax,ay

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
                plot(ball, screen3, hole,Strokes, lineplot=True, h=ph, k=pk,colour = "W")
                theta += v/150
                cos = math.cos(theta)
                sin = math.sin(theta)

                for event1 in pygame.event.get():

                    if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_d):

                        count2 += 1
                        endph = ph
                        endpk = pk
                        plot(ball, screen3, hole, Strokes, lineplot=True, h=endph, k=endpk,colour = "W")
                        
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
                for event2 in pygame.event.get():

                    if event2.type == pygame.MOUSEBUTTONDOWN:

                       
                        t1 = time.time()

                        pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()

                        i = 1040
                        while(True):
                            if(i == 1040):
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = -0.25

                                k = 1
                            if(i == 840):

                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = 0.25

                                k = 2

                            if(k == 1):
                                pygame.draw.rect(screen3, (255, 0, 0), [5, i, 20, 1040-i])
                                pygame.display.update()
                            if(k == 2):
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.draw.rect(screen3, (255, 0, 0), [5, i, 20, 200-(i-840)])
                                pygame.display.update()

                            flag = 0
                            for event1 in pygame.event.get():
                                if event1.type == pygame.MOUSEBUTTONDOWN:
                                    BALL_HIT_SOUND.play()
                        
                                    t2 = time.time()
                            
                            
                                    Strokes+=1
                            
                            

                                    T = t2 - t1
                                    u, a = Ball.move(T)
                                    
                                    sinendtheta = (tanendtheta) / (1+(tanendtheta)**2)**(1/2)
                                    cosendtheta = (1)/(1+(tanendtheta)**2)**(1/2)
                                    uy = u*(sinendtheta)
                                    ux = u*(cosendtheta)
                                    ax = a*cosendtheta
                                    ay = a*sinendtheta

                            

                                    while(u>0):
                                        if(ball.colliderect(Ob1)):
                                            if(ball.x - math.fabs(ux) <= 400):
                                                ux = -ux
                                                ax = -ax

                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)

                                                ux += ax
                                                uy -= ay
                                                
                                            if(ball.x + math.fabs(ux) >= 450):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 40):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 990):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax


                                        if(ball.colliderect(Ob2)):
                                            if(ball.x - math.fabs(ux) <= 700):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 750):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 100):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 1050):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax

                                
                                        if(ball.colliderect(Ob3)):
                                            if(ball.x - math.fabs(ux) <= 1000):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 1050):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 40):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 990):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax

                                        if(ball.colliderect(Ob4)):
                                            if(ball.x - math.fabs(ux) <= 1300):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(ball, ux, uy, ax, ay, case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 1350):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(ball, ux, uy, ax, ay, case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 100):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(ball, ux, uy, ax, ay, case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 1050):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(ball, ux, uy, ax, ay, case)
                                                uy += ay
                                                ux -= ax
                                
                                        
                                        if(ball.colliderect(lower)):
                                            uy = -uy
                                            ay = -ay
                                            ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                            
                                            ux -= ax
                                            uy += ay
                                        if(ball.colliderect(upper)):
                                            uy = -uy
                                            ay = -ay
                                            ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                            uy += ay
                                            ux -= ax
                                            

                                        if(ball.colliderect(right)):
                                            ux = -ux
                                            ax = -ax
                                            ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                            ux += ax
                                            uy -= ay
                                            
                                        if(ball.colliderect(left)):
                                            ux = -ux
                                            ax = -ax
                                            ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                            ux += ax
                                            uy -= ay
                                
                                        if(not ball.colliderect(left)):
                                            ball,ux,uy,ax,ay = D(ball,ux,uy,ax,ay,case)
                                    

                                        plot(ball, screen3, hole, Strokes, lineplot=False,h=endph, k=endpk, colour = "W")

        
                                        if ball.colliderect(hole):
                                    
                                            balls.clear()
                                            break
                                        ux -= ax
                                        uy -= ay
                                        u -= a

                            

                                    flag=1
                                    count2 += 1
                            i+=t
                            if(flag == 1):
                                break
                            
                    if(event1.type == pygame.QUIT):
                        pygame.quit()
                        break
            else:
                break


        while((event.type == pygame.KEYDOWN) and (event.key == pygame.K_a)):

            if(count2 == 0):

                ph -= v*sin
                pk -= v*cos
                plot(ball, screen3, hole, Strokes, lineplot=True, h=ph, k=pk,colour = "W")
                theta += v/150
                cos = math.cos(theta)
                sin = math.sin(theta)
                
                for event1 in pygame.event.get():

                    if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_a):

                        count2 += 1
                        endph = ph
                        endpk = pk
                        plot(ball, screen3, hole, Strokes, lineplot=True,h=endph, k=endpk, colour = "W")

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

                for event2 in pygame.event.get():

                    if event2.type == pygame.MOUSEBUTTONDOWN:

                        
                        t1 = time.time()

                        pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()

                        i=1040
                        while True:
                            if(i == 1040):
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = -0.25

                                k = 1
                            if(i == 840):

                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = 0.25

                                k = 2

                            if(k == 1):
                                pygame.draw.rect(screen3, (255, 0, 0), [5, i, 20, 1040-i])
                                pygame.display.update()
                            if(k == 2):
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.draw.rect(screen3, (255, 0, 0), [5, i, 20, 200-(i-840)])
                                pygame.display.update()

                            flag = 0
                            for event1 in pygame.event.get():
                                if event1.type==pygame.MOUSEBUTTONDOWN:

                                    BALL_HIT_SOUND.play()

                         

                        
                                    t2 = time.time()
                                    T = t2 - t1
                            
                                    Strokes+=1
                            

                                    u, a = Ball.move(T)

                                    sinendtheta = (tanendtheta) / (1+(tanendtheta)**2)**(1/2)
                                    cosendtheta = (1) / (1+(tanendtheta)**2)**(1/2)
                                    ux = u*cosendtheta
                                    uy = u*sinendtheta
                                    ax = a*cosendtheta
                                    ay = a*sinendtheta

                                    while(u > 0):

                                        if(ball.colliderect(Ob1)):
                                            if(ball.x - math.fabs(ux) <= 400):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 450):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 40):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 990):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                        
                                        elif(ball.colliderect(Ob2)):
                                            if(ball.x - math.fabs(ux) <= 700):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 750):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 100):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 1050):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax

                                        elif(ball.colliderect(Ob3)):
                                            if(ball.x - math.fabs(ux) <= 1000):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 1050):
                                                ux = -ux
                                                ax = -ax
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 40):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 990):
                                                uy = -uy
                                                ay = -ay
                                                ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                                uy += ay
                                                ux -= ax
                                        
                                        elif(ball.colliderect(Ob4)):
                                            if(ball.x - math.fabs(ux) <= 1300):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(ball, ux, uy, ax, ay, case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.x + math.fabs(ux) >= 1350):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(ball, ux, uy, ax, ay, case)
                                                ux += ax
                                                uy -= ay
                                            if(ball.y - math.fabs(uy) <= 100):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(ball, ux, uy, ax, ay, case)
                                                uy += ay
                                                ux -= ax
                                            if(ball.y + math.fabs(uy) >= 1050):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(ball, ux, uy, ax, ay, case)
                                                uy += ay
                                                ux -= ax
                                

                                        elif(ball.colliderect(lower)):
                                            uy = -uy
                                            ay = -ay
                                            ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                            uy += ay
                                            ux -= ax

                                        elif(ball.colliderect(upper)):
                                            uy = -uy
                                            ay = -ay
                                            ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                            uy += ay
                                            ux -= ax

                                        elif(ball.colliderect(right)):
                                            ux = -ux
                                            ax = -ax
                                            ball,ux,uy,ax,ax = A(ball,ux,uy,ax,ay,case)
                                            ux += ax
                                            uy -= ay

                                        elif(ball.colliderect(left)):
                                            ux = -ux
                                            ax = -ax
                                            ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                            ux += ax
                                            uy -= ay
                                        else:
                                            ball,ux,uy,ax,ay = A(ball,ux,uy,ax,ay,case)
                                
                                
                                                            
                                                            
                                        plot(ball, screen3, hole, Strokes, lineplot=False,h=endph, k=endpk,colour = "W")


                                        if ball.colliderect(hole):


                                            balls.clear()
                                            break


                                        ux -= ax
                                        uy -= ay
                                        u -= a
                            
                            
                            
                            
                                    flag=1      
                                    count2 += 1
                            i+=t
                            if flag==1:
                                break

                    if(event1.type == pygame.QUIT):
                        pygame.quit()
                        break
            else:
                break




    def plot(ball, screen3, hole, Strokes, lineplot, h , k, colour):

        pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])

        pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left
        
        pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower
        
        pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper
        
        pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right

        

        stroke_text=Strokes_font.render("Strokes : "+str(Strokes),True,(255,255,255))            #NUMBER OF STROKES
        screen3.blit(stroke_text,(880,0))

        

        if(colour == "R"):
            text3 = smallfont.render("X", True, (255, 0 , 0))
            screen3.blit(text3,(1880,0))
        if(colour == "W"):
            text3 = smallfont.render("X", True, (255,255,255))
            screen3.blit(text3,(1880,0))
        
        #obstacles for hole 3
        pygame.draw.rect(screen3,(0,0,0),(400,40,50,950))             #leftmost

        pygame.draw.rect(screen3,(0,0,0),(700,100,50,950))            #2nd from left
        
        pygame.draw.rect(screen3,(0,0,0),(1000,40,50,950))            #2nd from right

        pygame.draw.rect(screen3,(0,0,0),(1300,100,50,950))           #Rightmost



        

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

        global Ob1,Ob2,Ob3,Ob4
        Ob1 = pygame.Rect(400, 40, 50, 950)
        Ob2 = pygame.Rect(700, 100, 50, 950)
        Ob3 = pygame.Rect(1000, 40, 50, 950)
        Ob4 = pygame.Rect(1300, 100, 50, 950)
        

        
        count1 = 0
        count = 0
    
        while not done:
            
            mouse = pygame.mouse.get_pos()
            for event in pygame.event.get():

                count3 = 0
                if(count1 == 0):

                    ab = ball.x+150
                    
                    plot(ball, screen3,hole, Strokes, lineplot = False, h = ab, k = ball.y,colour = "W")

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        count1 += 1
                else:
                    if(count3 == 0):

                        ab = ball.x+150
                        plot(ball,screen3,hole, Strokes, lineplot = True,h =ab , k = ball.y, colour = "W")
                        count3 += 1
                    
                        game(ball,screen3,balls,event,count,hole)
                        
                
                if(event.type == pygame.MOUSEBUTTONDOWN):
                    if(1880<=mouse[0]<=1920 and 0<=mouse[1]<=40):
                        done = True
                
                if(event.type == pygame.QUIT):
                    done = True
            if(1880<=mouse[0]<=1920 and 0<=mouse[1]<=40):
                plot(ball,screen3,hole,Strokes,lineplot = False, h = 0, k = 0, colour = "R")

    play()

if(__name__ == "__main__"):
    hole3()
        
