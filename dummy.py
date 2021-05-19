if __name__=='__main__':

    import pygame
    from setup import Ball
    import math
    import time
    import hole4_3

    screen3 = pygame.display.set_mode()

    pygame.display.toggle_fullscreen()

    pygame.display.set_caption("MiniGolf!")

    global ball
    ball=pygame.draw.circle(screen3,(0,0,0),(150,540),20)
    balls=[]
    balls.append(balls)


    Strokes=0
    
    pygame.mixer.init()
    BALL_HIT_SOUND = pygame.mixer.Sound("BALL_HIT_SOUNDS.mp3")
    BALL_FALL_SOUND = pygame.mixer.Sound("BALL_FALL_SOUNDS.mp3")

    Ob_VEL=10
    c_count=1
    while c_count<100:


        def plot(screen3, Strokes, lineplot, h , k, colour):

                '''
                pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])
                
                global left,lower,upper,right
                left = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left
                
                lower = pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower
                
                upper = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper
                
                right = pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right
                '''
                

                stroke_text=Strokes_font.render("Strokes : "+str(Strokes),True,(255,255,255))            #NUMBER OF STROKES
                screen3.blit(stroke_text,(880,0))


                global hole
                hole=pygame.draw.circle(screen3,(0,0,0),(1770,540),20)

                if(colour == "R"):
                    text3 = smallfont.render("X", True, (255, 0 , 0))
                    screen3.blit(text3,(1880,0))
                if(colour == "W"):
                    text3 = smallfont.render("X", True, (255,255,255))
                    screen3.blit(text3,(1880,0))
                    
                
                #obstacles for hole 3
                global Ob1,Ob2,Ob1U,Ob1D,Ob1L,Ob1R,Ob2U,Ob2D,Ob2L,Ob2R
                Ob1 = pygame.draw.rect(screen3,(0,0,0),(Ob1.x,Ob1.y,60,300))            #leftmost
                Ob1U = pygame.Rect(400,40,50,20)
                Ob1D = pygame.Rect(400,990,50,20)
                Ob1L = pygame.Rect(400,40,20,950)
                Ob1R = pygame.Rect(450,40,20,950)
                '''
                Ob2 = pygame.draw.rect(screen3,(0,0,0),(1400,540,60,300))            #2nd from left
                Ob2U = pygame.Rect(700,100,50,20)
                Ob2D = pygame.Rect(700,1050,50,20)
                Ob2L = pygame.Rect(700,100,20,950)
                Ob2R = pygame.Rect(750,100,20,950)
                '''
                
                #c_count=1
                '''
                    if c_count%2!=0:
                        Ob1.y-=Ob_VEL
                    if c_count%2==0:
                        Ob1.y+=Ob_VEL
                    if Ob1.y==40:
                        c_count+=1
                    if 
                 '''   

                '''
                c_count=1
                while c_count:
                    if ball.colliderect(upper):
                        c_count+=1
                    if ball.colliderect(lower):
                        c_count+=1
                    if c_count%2==1:
                        Ob1.y-=Ob_VEL
                    if c_count%2==0:
                        Ob1.Y+=Ob1_VEL
                '''    

               

                #screen2.blit(flag,(1740,570))



                
                pygame.draw.circle(screen3,Ball.colour(),(ball.x,ball.y),Ball.radius())

                

                if(lineplot == True) and len(balls)==1:
                    line =  pygame.draw.line(screen3, (255, 255, 255),(ball.x, ball.y), (h,k))

                
                
                pygame.display.update()

        
        
        def plot2(screen3):

                
                pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])
                
                global left,lower,upper,right
                left = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left
                
                lower = pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower
                
                upper = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper
                
                right = pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right
                
                
                '''
                stroke_text=Strokes_font.render("Strokes : "+str(Strokes),True,(255,255,255))            #NUMBER OF STROKES
                screen3.blit(stroke_text,(880,0))
                '''

                global hole
                hole=pygame.draw.circle(screen3,(0,0,0),(1770,540),20)

                '''
                if(colour == "R"):
                    text3 = smallfont.render("X", True, (255, 0 , 0))
                    screen3.blit(text3,(1880,0))
                if(colour == "W"):
                    text3 = smallfont.render("X", True, (255,255,255))
                    screen3.blit(text3,(1880,0))
                '''  
                
                #obstacles for hole 3
                #global Ob1,Ob2,Ob1U,Ob1D,Ob1L,Ob1R,Ob2U,Ob2D,Ob2L,Ob2R
                Ob1 = pygame.draw.rect(screen3,(0,0,0),(Ob.x,Ob.y,60,300))            #leftmost
                Ob1U = pygame.Rect(400,40,50,20)
                Ob1D = pygame.Rect(400,990,50,20)
                Ob1L = pygame.Rect(400,40,20,950)
                Ob1R = pygame.Rect(450,40,20,950)
                '''
                Ob2 = pygame.draw.rect(screen3,(0,0,0),(1400,540,60,300))            #2nd from left
                Ob2U = pygame.Rect(700,100,50,20)
                Ob2D = pygame.Rect(700,1050,50,20)
                Ob2L = pygame.Rect(700,100,20,950)
                Ob2R = pygame.Rect(750,100,20,950)
                '''
                
                #c_count=1
                '''
                    if c_count%2!=0:
                        Ob1.y-=Ob_VEL
                    if c_count%2==0:
                        Ob1.y+=Ob_VEL
                    if Ob1.y==40:
                        c_count+=1
                    if 
                 '''   

                '''
                c_count=1
                while c_count:
                    if ball.colliderect(upper):
                        c_count+=1
                    if ball.colliderect(lower):
                        c_count+=1
                    if c_count%2==1:
                        Ob1.y-=Ob_VEL
                    if c_count%2==0:
                        Ob1.Y+=Ob1_VEL
                '''    

               

                #screen2.blit(flag,(1740,570))



                
                pygame.draw.circle(screen3,Ball.colour(),(ball.x,ball.y),Ball.radius())

                
                '''
                if(lineplot == True) and len(balls)==1:
                    line =  pygame.draw.line(screen3, (255, 255, 255),(ball.x, ball.y), (h,k))
                '''
                
                
                pygame.display.update()        
        


        global left,lower,upper,right
        left = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left
                
        lower = pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower
                
        upper = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper
                
        right = pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right

        global Ob1
        Ob=pygame.Rect(700,390,60,300)
        #Ob1=pygame.draw.rect(screen3,(0,0,0),(Ob1.x,Ob1.y,60,300))

        for ball in balls:
            if c_count!=0:
                Ob.y-=Ob_VEL
                plot2(screen3)
                
                
            if c_count==0:
                Ob.y+=Ob_VEL
                plot2(screen3)
                
            if Ob1.colliderect(upper):
                c_count+=1
                if c_count%2==0:
                    Ob.y+=Ob_VEL
                    plot2(screen3)

            if Ob1.colliderect(lower):
                c_count+=1
                if c_count%2==1:
                    Ob.y-=Ob_VEL
                    plot2(screen3)
    




        def hole4_2(Strokes):

            #balls=[]

            pygame.init()
            screen3 = pygame.display.set_mode()
            pygame.display.toggle_fullscreen()
            capt = pygame.display.set_caption("MiniGolf!")
            smallfont = pygame.font.SysFont("Corbel",45)
            
            Strokes_font=pygame.font.SysFont("Corbel",40)
            

            def A(ux,uy,ax,ay,case):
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

            def D(ux,uy,ax,ay,case):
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

            def game(screen3,balls,event):

                global ball
                nonlocal Strokes
                
                
                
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
                        plot(screen3,Strokes, lineplot=True, h=ph, k=pk,colour = "W")
                        theta += v/150
                        cos = math.cos(theta)
                        sin = math.sin(theta)

                        for event1 in pygame.event.get():

                            if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_d):

                                count2 += 1
                                endph = ph
                                endpk = pk
                                plot(screen3,Strokes, lineplot=True, h=endph, k=endpk,colour = "W")
                                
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
                                                    if(ball.colliderect(Ob1L)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob1R)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob1U)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if(ball.colliderect(Ob1D)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if((ball.colliderect(Ob1U) and ball.colliderect(Ob1L)) or (ball.colliderect(Ob1U) and ball.colliderect(Ob1R)) or (ball.colliderect(Ob1D) and ball.colliderect(Ob1L)) or (ball.colliderect(Ob1D) and ball.colliderect(Ob1R))):
                                                        ball,ux,uy,ax,ay = D(ux,uy,ax,ay,case)

                                                if(ball.colliderect(Ob2)):
                                                    if(ball.colliderect(Ob2L)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob2R)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob2U)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if(ball.colliderect(Ob2D)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if((ball.colliderect(Ob2U) and ball.colliderect(Ob2L)) or (ball.colliderect(Ob2U) and ball.colliderect(Ob2R)) or (ball.colliderect(Ob2D) and ball.colliderect(Ob2L)) or (ball.colliderect(Ob2D) and ball.colliderect(Ob2R))):
                                                        ball,ux,uy,ax,ay = D(ux,uy,ax,ay,case)

                                                
                                        
                                                
                                                if(ball.colliderect(lower)):
                                                    uy = -uy
                                                    ay = -ay
                                                    ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)

                                                    ux -= ax
                                                    uy += ay
                                                if(ball.colliderect(upper)):
                                                    uy = -uy
                                                    ay = -ay
                                                    ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                    uy += ay
                                                    ux -= ax
                                                    

                                                if(ball.colliderect(right)):
                                                    pygame.quit()
                                                    hole4_3.hole4_3(Strokes)
                                                    flag = 1
                                                    break
                                                    
                                                if(ball.colliderect(left)):
                                                    
                                                    ux = -ux
                                                    ax = -ax
                                                    ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)
                                                    
                                                    ux += ax
                                                    uy -= ay
                                                    
                                                    
                                        
                                                if(not ball.colliderect(left)):
                                                    ball,ux,uy,ax,ay = D(ux,uy,ax,ay,case)
                                            

                                                plot(screen3,Strokes, lineplot=False,h=endph, k=endpk, colour = "W")

                                                if ball.colliderect(hole):
                                                    HOLE=1

                                                    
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
                        plot(screen3,Strokes, lineplot=True, h=ph, k=pk,colour = "W")
                        theta += v/150
                        cos = math.cos(theta)
                        sin = math.sin(theta)
                        
                        for event1 in pygame.event.get():

                            if(event1.type == pygame.KEYDOWN and event1.key == pygame.K_a):

                                count2 += 1
                                endph = ph
                                endpk = pk
                                plot(screen3, Strokes, lineplot=True,h=endph, k=endpk, colour = "W")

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
                                                    if(ball.colliderect(Ob1L)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob1R)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob1U)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if(ball.colliderect(Ob1D)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if((ball.colliderect(Ob1U) and ball.colliderect(Ob1L)) or (ball.colliderect(Ob1U) and ball.colliderect(Ob1R)) or (ball.colliderect(Ob1D) and ball.colliderect(Ob1L)) or (ball.colliderect(Ob1D) and ball.colliderect(Ob1R))):
                                                        ball,ux,uy,ax,ay = A(ux,uy,ax,ay,case)

                                                if(ball.colliderect(Ob2)):
                                                    if(ball.colliderect(Ob2L)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob2R)):
                                                        ux = -ux
                                                        ax = -ax
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        ux += ax
                                                        uy -= ay
                                                    if(ball.colliderect(Ob2U)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if(ball.colliderect(Ob2D)):
                                                        uy = -uy
                                                        ay = -ay
                                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                        uy += ay
                                                        ux -= ax
                                                    if((ball.colliderect(Ob2U) and ball.colliderect(Ob2L)) or (ball.colliderect(Ob2U) and ball.colliderect(Ob2R)) or (ball.colliderect(Ob2D) and ball.colliderect(Ob2L)) or (ball.colliderect(Ob2D) and ball.colliderect(Ob2R))):
                                                        ball,ux,uy,ax,ay = A(ux,uy,ax,ay,case)

                                                

                                                if(ball.colliderect(lower)):
                                                    uy = -uy
                                                    ay = -ay
                                                    ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)

                                                    ux -= ax
                                                    uy += ay
                                                if(ball.colliderect(upper)):
                                                    uy = -uy
                                                    ay = -ay
                                                    ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                    uy += ay
                                                    ux -= ax

                                                if(ball.colliderect(right)):
                                                    pygame.quit()
                                                    hole4_3.hole4_3(Strokes)
                                                    flag = 1
                                                    break

                                                if(ball.colliderect(left)):
                                                    ux = -ux
                                                    ax = -ax
                                                    ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)
                                                    
                                                    ux += ax
                                                    uy -= ay
                                                    
                                                else:
                                                    ball,ux,uy,ax,ay = A(ux,uy,ax,ay,case)
                                        
                                        
                                                                    
                                                                    
                                                plot(screen3,Strokes, lineplot=False,h=endph, k=endpk,colour = "W")

                                                if ball.colliderect(hole):
                                                    
                                                    HOLE=1
                                                    #hole4_3()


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



            '''
            def plot(screen3, Strokes, lineplot, h , k, colour):

                
                pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])
                
                global left,lower,upper,right
                left = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left
                
                lower = pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower
                
                upper = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper
                
                right = pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right
                
                

                stroke_text=Strokes_font.render("Strokes : "+str(Strokes),True,(255,255,255))            #NUMBER OF STROKES
                screen3.blit(stroke_text,(880,0))


                global hole
                hole=pygame.draw.circle(screen3,(0,0,0),(1770,540),20)

                if(colour == "R"):
                    text3 = smallfont.render("X", True, (255, 0 , 0))
                    screen3.blit(text3,(1880,0))
                if(colour == "W"):
                    text3 = smallfont.render("X", True, (255,255,255))
                    screen3.blit(text3,(1880,0))
                    
                
                #obstacles for hole 3
                global Ob1,Ob2,Ob1U,Ob1D,Ob1L,Ob1R,Ob2U,Ob2D,Ob2L,Ob2R
                Ob1 = pygame.draw.rect(screen3,(0,0,0),(700,540,60,300))            #leftmost
                Ob1U = pygame.Rect(400,40,50,20)
                Ob1D = pygame.Rect(400,990,50,20)
                Ob1L = pygame.Rect(400,40,20,950)
                Ob1R = pygame.Rect(450,40,20,950)

                Ob2 = pygame.draw.rect(screen3,(0,0,0),(1400,540,60,300))            #2nd from left
                Ob2U = pygame.Rect(700,100,50,20)
                Ob2D = pygame.Rect(700,1050,50,20)
                Ob2L = pygame.Rect(700,100,20,950)
                Ob2R = pygame.Rect(750,100,20,950)
                
                
                #c_count=1
                
                    if c_count%2!=0:
                        Ob1.y-=Ob_VEL
                    if c_count%2==0:
                        Ob1.y+=Ob_VEL
                    if Ob1.y==40:
                        c_count+=1
                    if 
                    

            
                c_count=1
                while c_count:
                    if ball.colliderect(upper):
                        c_count+=1
                    if ball.colliderect(lower):
                        c_count+=1
                    if c_count%2==1:
                        Ob1.y-=Ob_VEL
                    if c_count%2==0:
                        Ob1.Y+=Ob1_VEL
                 

               

                #screen2.blit(flag,(1740,570))



                
                pygame.draw.circle(screen3,Ball.colour(),(ball.x,ball.y),Ball.radius())

                

                if(lineplot == True) and len(balls)==1:
                    line =  pygame.draw.line(screen3, (255, 255, 255),(ball.x, ball.y), (h,k))

                
                
                pygame.display.update()

            '''


            
            
            


            def play():
                
                screen3 = pygame.display.set_mode()

                pygame.display.toggle_fullscreen()

                pygame.display.set_caption("MiniGolf!")

                '''
                global Ob1,Ob2,Ob1U,Ob1D,Ob1L,Ob1R,Ob2U,Ob2D,Ob2L,Ob2R
                Ob1 = pygame.draw.rect(screen3,(0,0,0),(700,540,60,300))            #leftmost
                Ob1U = pygame.Rect(400,40,50,20)
                Ob1D = pygame.Rect(400,990,50,20)
                Ob1L = pygame.Rect(400,40,20,950)
                Ob1R = pygame.Rect(450,40,20,950)

                c_count=1
                '''

                ball=pygame.draw.circle(screen3,(0,0,0),(150,540),20)
                balls=[]
                balls.append(balls)


                global right,left,upper,lower

                

                '''
                global ball
                t = (150,540)
                ball = Ball.plot(screen3,t)
                balls.append(ball)
                '''
                
                count1 = 0

                done=False
                
                while not done:

                    while c_count<100:

                        
                        if c_count%2!=0:
                            Ob1.y-=Ob_VEL
                        if c_count%2==0:
                            Ob1.y+=Ob_VEL
                        if Ob1.y==40:
                            c_count+=1
                        if Ob1.y==750:
                            c_count+=1
                        
                        mouse = pygame.mouse.get_pos()

                    
                    
                    
                        for event in pygame.event.get():

                            count3 = 0
                            if(count1 == 0):

                                ab = ball.x+150
                            
                                plot(screen3,Strokes, lineplot = False, h = ab, k = ball.y,colour = "W")

                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    count1 += 1
                            else:
                                if(count3 == 0):

                                    ab = ball.x+150
                                    plot(screen3,Strokes, lineplot = True,h =ab , k = ball.y, colour = "W")
                                    count3 += 1
                            
                                    game(screen3,balls,event)
                                
                        
                            if(event.type == pygame.MOUSEBUTTONDOWN):
                                if(1880<=mouse[0]<=1920 and 0<=mouse[1]<=40):
                                    done = True
                        
                            if(event.type == pygame.QUIT):
                                done = True

                            
                        if(1880<=mouse[0]<=1920 and 0<=mouse[1]<=40):
                            plot(screen3,Strokes,lineplot = False, h = 0, k = 0, colour = "R")

        
    c_count=1
    while c_count<100:
        if c_count%2!=0:
            Ob1.y-=Ob_VEL
        if c_count%2==0:
            Ob1.y+=Ob_VEL
        if Ob1.y==40:
            c_count+=1
        if Ob1.y==750:
            c_count+=1
        play()
        
                

                
