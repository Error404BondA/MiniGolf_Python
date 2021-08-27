import pygame
from __levels__.setup import Ball
from __levels__.hole3 import hole3
import math
import time
import os
from __levels__.physics import obstacle_create, obstacle_collide

pygame.mixer.init()
BALL_HIT_SOUND = pygame.mixer.Sound("Media\\BALL_HIT_SOUNDS.wav")
BALL_FALL_SOUND = pygame.mixer.Sound("Media\\BALL_FALL_SOUNDS.wav")

"""
For Logic refer - game.py - documentation
"""


def hole2(obj1, cursor1, Strokes1, user_text1):
    global obj, cursor, Strokes, user_text
    obj = obj1
    cursor = cursor1
    Strokes = Strokes1
    user_text = user_text1

    balls = []

    pygame.init()
    screen3 = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    capt = pygame.display.set_caption("MiniGolf!")
    smallfont = pygame.font.SysFont("Corbel", 45)

    Strokes_font = pygame.font.SysFont("Corbel", 40)

    def transition():
        pygame.init()
        screen5 = pygame.display.set_mode()
        pygame.display.toggle_fullscreen()
        capt = pygame.display.set_caption("MiniGolf!")

        smallfont2 = pygame.font.SysFont("Corbel", 70)
        text31 = smallfont2.render("Level 2 Complete!", True, (255, 255, 255))
        text32 = smallfont2.render("Strokes = " + str(Strokes), True, (255, 255, 255))
        text33 = smallfont2.render("Click anywhere to Continue!", True, (255, 255, 255))

        done = False
        while not done:
            for event2 in pygame.event.get():
                screen5.fill((0, 175, 0))
                screen5.blit(text31, (710, 270))
                screen5.blit(text32, (800, 450))
                screen5.blit(text33, (630, 600))

                if event2.type == pygame.MOUSEBUTTONDOWN:
                    file = open("Database\\Data.csv", "r+")
                    temp = open("Database\\Temp.csv", "w")
                    reader = csv.reader(file)
                    writer = csv.writer(temp)
                    for row in reader:
                        try:
                            if (
                                row[0].strip().upper()
                                == user_text.strip().strip().upper()
                            ):
                                row = row[0:2:] + ["hole3"] + [tup] + [Strokes]
                            writer.writerow(row)
                        except IndexError:
                            continue
                        except:
                            break
                    file.close()
                    temp.close()
                    os.remove("Database\\Data.csv")
                    os.rename("Database\\Temp.csv", "Database\\Data.csv")
                    pygame.quit()
                    hole3(user_text.strip(), Strokes)
                    done = True

                if event2.type == pygame.QUIT:
                    done = True
            pygame.display.flip()

    def hit(ux, uy, ax, ay, case):
        if case == 0:
            ball.x += ux - ax / 2
        if case == 1:
            ball.x += ux - ax / 2
            ball.y -= uy - ay / 2
        elif case == 2:
            ball.x -= ux - ax / 2
            ball.y -= uy - ay / 2
        elif case == 3:
            ball.x -= ux - ax / 2
            ball.y += uy - ay / 2
        else:
            ball.x += ux - ax / 2
            ball.y += uy - ay / 2
        return ball, ux, uy, ax, ay

    

    def game(screen3, balls, event):

        global Strokes, ball

        v = 1
        theta = v / 150
        cos = math.cos(theta)
        sin = math.sin(theta)
        ph = ball.x + 150
        pk = ball.y
        count2 = 0

        case=0
        tanendtheta=0
    
        while True:
            pygame.event.pump()
            key = pygame.key.get_pressed()
            if key[pygame.K_d]:
                v=1
                ph -= v * sin
                pk += v * cos
                plot(screen2, Strokes, lineplot=True, h=ph, k=pk, colour="W")
                

                theta += v / 150

                cos = math.cos(theta)
                sin = math.sin(theta)

            elif not key[pygame.K_d]:
                endph=ph
                endpk=pk

                
                plot(screen2, Strokes, lineplot=True, h=endph, k=endpk, colour="W")

                       
                if endph > ball.x and endpk > ball.y:
                    tanendtheta = (endpk - ball.y) / (endph - ball.x)
                    case = 4

                elif endph < ball.x and endpk > ball.y:
                    tanendtheta = (endpk - ball.y) / (ball.x - endph)
                    case = 3

                elif endph < ball.x and endpk < ball.y:
                    tanendtheta = (ball.y - endpk) / (ball.x - endph)
                    case = 2

                elif endph > ball.x and endpk < ball.y:
                    tanendtheta = (ball.y - endpk) / (endph - ball.x)
                    case = 1

                    

            if key[pygame.K_a]:
                v = (-1)
                ph -= v * sin
                pk += v * cos
                plot(screen2, Strokes, lineplot=True, h=ph, k=pk, colour="W")
                 
                theta += v / 150
                
                cos = math.cos(theta)
                sin = math.sin(theta)

            elif not key[pygame.K_a]:
                endph=ph
                endpk=pk

                
                plot(screen2, Strokes, lineplot=True, h=endph, k=endpk, colour="W")

                if endph > ball.x and endpk < ball.y:
                    tanendtheta = (ball.y - endpk) / (endph - ball.x)
                    case = 1

                elif endph < ball.x and endpk < ball.y:
                    tanendtheta = (ball.y - endpk) / (ball.x - endph)
                    case = 2

                elif endph < ball.x and endpk > ball.y:
                    tanendtheta = (endpk - ball.y) / (ball.x - endph)
                    case = 3

                elif endph > ball.x and endpk > ball.y:
                    tanendtheta = (endpk - ball.y) / (endph - ball.x)
                    case = 4

            if key[pygame.K_SPACE]:
                t1=time.time()
                i = 1040
                flag=0
                while True:

                    if i == 1040:

                    # plotting the power indicator with "t" which is the speed with which it rises up
                        pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()
                        t = -0.25

                        # a variable "k" for case detection
                        k = 1
                    if i == 840:

                        # plotting the power indicator with "t" which is the speed with which is falls down
                        pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()
                        t = 0.25

                                        # a variable "k" for case detection
                        k = 2

                                    # plotting the power indicator
                    if k == 1:
                        pygame.draw.rect(screen2, (255, 0, 0), [5, i, 20, 1040 - i])
                        pygame.display.update()
                    if k == 2:
                        pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                        pygame.draw.rect(
                            screen2, (255, 0, 0), [5, i, 20, 200 - (i - 840)]
                        )
                        pygame.display.update()

                    for event1 in pygame.event.get():
                        if event1.type==pygame.MOUSEBUTTONDOWN:
                            flag=1
                            t2=time.time()
                            T=t2-t1
                            u,a=Ball.move(T)

                            # calculating the sine and cosine of the final angle made by the line with the horizontal from tanendtheta
                            sinendtheta = (tanendtheta) / (
                                1 + (tanendtheta) ** 2
                            ) ** (1 / 2)
                            cosendtheta = (1) / (1 + (tanendtheta) ** 2) ** (1 / 2)

                            # initialising the x component and the y components of the velocity and deceleration of the ball
                            uy = u * (sinendtheta)
                            ux = u * (cosendtheta)
                            ax = a * cosendtheta
                            ay = a * sinendtheta

                            # running a while loop till the ball comes to rest and moving the ball till it does
                            while u > 0:

                                # checking if during the motion the ball has collided with any obstacles named as Ob1, Ob2.... Obn (in all the maps)
                                """
                                                For this we get the surface with which the ball has collided from the coordinates of the centre of the circle just 1s before the collision
                                                Changing the values of the components that needs to be changed to reflect the ball from that surface
                                                Calling the respective functions to handle the case of direction and return it for plotting on the screen
                                                Same logic holds for each obstacle
                                """

                                Ob_boolean = obstacle_collide(ob=Ob_bounds, ball=ball)
                
                                for j in Ob_boolean:
                                    if j[0] and len(j) > 1:
                                        uy = -uy
                                        ay = -ay
                                        ball, ux, uy, ax, ay = hit(
                                            ux, uy, ax, ay, case
                                        )

                                        uy += ay
                                        ux -= ax

                                    if j[1]:
                                        uy = -uy
                                        ay = -ay
                                        ball, ux, uy, ax, ay = hit(
                                            ux, uy, ax, ay, case
                                        )

                                        uy += ay
                                        ux -= ax
                                    if j[2]:
                                        ux = -ux
                                        ax = -ax
                                        ball, ux, uy, ax, ay = hit(
                                            ux, uy, ax, ay, case
                                        )

                                        ux += ax
                                        uy -= ay
                                    if j[3]:
                                        ux = -ux
                                        ax = -ax
                                        ball, ux, uy, ax, ay = hit(
                                            ux, uy, ax, ay, case
                                        )

                                        ux += ax
                                        uy -= ay
                                    
                                        
                                if ball.colliderect(hole):
                                    BALL_FALL_SOUND.play()

                                    sql = (
                                        "update data set Current_Strokes = {},"
                                        " Hole = 'hole2' where Name = '{}'".format(
                                            Strokes, user_text.strip()
                                        )

                                    )
                                    cursor.execute(sql)
                                    obj.commit()
                                    hole2(obj, cursor, Strokes, user_text.strip())
                                    # clearing the list balls i.e. removing the element ball from the list balls
                                    balls.clear()
                                    break

                                else:
                                    ball, ux, uy, ax, ay = hit(
                                        ux, uy, ax, ay, case
                                    )

                                # plotting the new coordinates of the ball from def plot()
                                plot(
                                    screen2,
                                    Strokes,
                                    lineplot=False,
                                    h=endph,
                                    k=endpk,
                                    colour="W",
                                )
                                

                                if condition == True:
                                    if ball.colliderect(mybox):

                                        condition = False
                                        u, a = Ball.move(T, u=u, box=True)
                                        ux = u * cosendtheta
                                        uy = u * sinendtheta
                                        ax = a * cosendtheta
                                        ay = a * sinendtheta
                                        plot(
                                            screen2,
                                            Strokes,
                                            lineplot=False,
                                            h=endph,
                                            k=endpk,
                                            colour="W",
                                        )

                                # changing the components of velocity for the normal case
                                ux -= ax
                                uy -= ay

                                # changing the net velocity
                                u -= a
                                
                            
                            

                    
                    i=i+t
                    if flag==1:
                        break
                break

    def plot(screen3, Strokes, lineplot, h, k, colour):

        pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])

        global left, lower, upper, right

        left = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left

        lower = pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower

        upper = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper

        right = pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right

        stroke_text = Strokes_font.render(
            "Strokes : " + str(Strokes), True, (255, 255, 255)
        )  # NUMBER OF STROKES
        screen3.blit(stroke_text, (880, 0))

        level_displayer = Strokes_font.render("Level :- Level 2", True, (255, 255, 255))
        screen3.blit(level_displayer, (30, 0))

        if colour == "R":
            text3 = smallfont.render("X", True, (255, 0, 0))
            screen3.blit(text3, (1880, 0))
        if colour == "W":
            text3 = smallfont.render("X", True, (255, 255, 255))
            screen3.blit(text3, (1880, 0))

        # obstacles for hole 2
        global Ob1, Ob2, Ob3
        Ob1 = pygame.draw.rect(screen3, (0, 0, 0), (400, 400, 250, 250))  # leftmost

        Ob2 = pygame.draw.rect(screen3, (0, 0, 0), (900, 40, 700, 430))  # upper

        Ob3 = pygame.draw.rect(screen3, (0, 0, 0), (900, 580, 700, 490))  # lower

        global Ob_bounds
        Ob_bounds = obstacle_create(Ob1, Ob2, Ob3)

        global hole
        # screen2.blit(flag,(1740,570))
        hole = pygame.draw.circle(screen3, (0, 0, 0), (1770, 540), 20)

        pygame.draw.circle(screen3, tup, (ball.x, ball.y), Ball.radius())

        if (lineplot == True) and len(balls) == 1:
            line = pygame.draw.line(screen3, (255, 255, 255), (ball.x, ball.y), (h, k))

        pygame.display.update()

    def play():
        screen3 = pygame.display.set_mode()

        pygame.display.toggle_fullscreen()

        pygame.display.set_caption("MiniGolf!")

        done = False

        global ball, tup
        t = (150, 540)
        ball, tup = Ball.plot(screen3, t, user_text, cursor)
        balls.append(ball)

        count1 = 0

        while not done:

            mouse = pygame.mouse.get_pos()
            for event in pygame.event.get():

                count3 = 0
                if count1 == 0:

                    ab = ball.x + 150

                    plot(screen3, Strokes, lineplot=False, h=ab, k=ball.y, colour="W")

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        count1 += 1
                else:
                    if count3 == 0:

                        ab = ball.x + 150
                        plot(
                            screen3, Strokes, lineplot=True, h=ab, k=ball.y, colour="W"
                        )
                        count3 += 1

                        game(screen3, balls, event)

                        if balls == []:
                            done = True
                            transition()
                            break

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                        done = True

                if event.type == pygame.QUIT:
                    done = True
            if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                plot(screen3, Strokes, lineplot=False, h=0, k=0, colour="R")
            pygame.display.flip()

        pygame.quit()

    play()
