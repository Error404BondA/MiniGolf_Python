# imports
import time
import math
from __levels__.hole2 import hole2
from __levels__.setup import Ball
import pygame
import random
from __levels__.physics import obstacle_create, obstacle_collide

pygame.mixer.init()
BALL_HIT_SOUND = pygame.mixer.Sound("Media\\BALL_HIT_SOUNDS.wav")
BALL_FALL_SOUND = pygame.mixer.Sound("Media\\BALL_FALL_SOUNDS.wav")


# defining a function for the transition between Map-1 and Map-2
def transition():

    # initialising the required variables to their defaults
    screen4 = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    capt = pygame.display.set_caption("MiniGolf!")

    # creating the text for the transition screen
    smallfont2 = pygame.font.SysFont("Corbel", 70)
    text31 = smallfont2.render("Level 1 Complete!", True, (255, 255, 255))
    text32 = smallfont2.render("Strokes = " + str(Strokes), True, (255, 255, 255))
    text33 = smallfont2.render("Click anywhere to Continue!", True, (255, 255, 255))

    # declaring a while loop use the event logger
    done = False
    while not done:

        # using the for loop to sequence through the event log
        for event2 in pygame.event.get():

            # superposing the required text onto the transition screen
            screen4.fill((0, 175, 0))
            screen4.blit(text31, (710, 270))
            screen4.blit(text32, (800, 450))
            screen4.blit(text33, (630, 600))

            # checking for a MOUSEBUTTONDOWN event so that the transition can be made to the next screen
            if event2.type == pygame.MOUSEBUTTONDOWN:
                hole2()
                done = True

            # checking for a QUIT event in case the user clicks on the "X" button from the taskbar
            if event2.type == pygame.QUIT:
                done = True

        # updating the display
        pygame.display.flip()


# defining a function to repetitively move the ball according to the case from def game()
def hit(ux, uy, ax, ay, case):

    """
    When the key A is pressed, moving the ball along the direction set by the User(all angles are taken in the direction of rotation of the line)
    case 1 => when the line makes an angle between 0 to 90 degrees with the horizontal
    case 2 => when the line makes an angle between 90 and 180 degrees with the horizontal
    case 3 => when the line makes an angle between 180 and 270 degrees with the horizontal
    case 4 (else case) => when the line makes an angle 270 and 360 degrees with the horizontal

    Then we change the x and y coordinates of the ball accordingly
    """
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

    # returning the changed values to def game()
    return ball, ux, uy, ax, ay


def game(screen2, balls, event):

    # making the variable Strokes global

    global Strokes, condition, ball

    # declaring a variable v to set the speed of the line around the centre of the ball
    v = 2

    # declaring a variable theta which is the angle it moves by in 1s
    theta = v / 150

    # storing the cosine and the sine of the angle to split the velocity of the tip of the line into two components v*sin(theta) and v*cos(theta)
    cos = math.cos(theta)
    sin = math.sin(theta)

    # the changing end point of the line plotted is given by ph and pk which readily changes according to the velocity at that point
    ph = ball.x + 150
    pk = ball.y

    # checking for KEYDOWN event and taking the keypressed(K_d)

    case = 0
    tanendtheta = 0

    while True:
        pygame.event.pump()
        key = pygame.key.get_pressed()
        if key[pygame.K_d]:
            v = 2
            ph -= v * sin
            pk += v * cos
            plot(screen2, Strokes, lineplot=True, h=ph, k=pk, colour="W")

            theta += v / 150

            cos = math.cos(theta)
            sin = math.sin(theta)

        elif not key[pygame.K_d]:
            endph = ph
            endpk = pk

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
            v = -2
            ph -= v * sin
            pk += v * cos
            plot(screen2, Strokes, lineplot=True, h=ph, k=pk, colour="W")

            theta += v / 150

            cos = math.cos(theta)
            sin = math.sin(theta)

        elif not key[pygame.K_a]:
            endph = ph
            endpk = pk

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

        if key[pygame.K_ESCAPE]:
            pygame.quit()
            break

        if key[pygame.K_SPACE]:
            t1 = time.time()
            i = 1040
            flag = 0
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
                    pygame.draw.rect(screen2, (255, 0, 0), [5, i, 20, 200 - (i - 840)])
                    pygame.display.update()

                for event1 in pygame.event.get():
                    if event1.type == pygame.MOUSEBUTTONDOWN:
                        Strokes += 1
                        flag = 1
                        t2 = time.time()
                        T = t2 - t1
                        u, a = Ball.move(T)

                        # calculating the sine and cosine of the final angle made by the line with the horizontal from tanendtheta
                        sinendtheta = (tanendtheta) / (1 + (tanendtheta) ** 2) ** (
                            1 / 2
                        )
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
                                    ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                    uy += ay
                                    ux -= ax

                                if j[1]:
                                    uy = -uy
                                    ay = -ay
                                    ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                    uy += ay
                                    ux -= ax
                                if j[2]:
                                    ux = -ux
                                    ax = -ax
                                    ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                    ux += ax
                                    uy -= ay
                                if j[3]:
                                    ux = -ux
                                    ax = -ax
                                    ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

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
                                ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                            if ball.colliderect(lower):
                                uy = -uy
                                ay = -ay
                                ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                ux -= ax
                                uy += ay
                            if ball.colliderect(upper):
                                uy = -uy
                                ay = -ay
                                ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                uy += ay
                                ux -= ax

                            if ball.colliderect(right):
                                ux = -ux
                                ax = -ax
                                ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                ux += ax
                                uy -= ay

                            if ball.colliderect(left):
                                ux = -ux
                                ax = -ax
                                ball, ux, uy, ax, ay = hit(ux, uy, ax, ay, case)

                                ux += ax
                                uy -= ay

                            # plotting the new coordinates of the ball from def plot()
                            plot(screen2, Strokes, lineplot=False, h=endph, k=endpk)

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
                                    )

                            # changing the components of velocity for the normal case
                            ux -= ax
                            uy -= ay

                            # changing the net velocity
                            u -= a

                i = i + t
                if flag == 1:
                    break
            break

    # declaring a function plot which plots the required obstacles, ball, etc. on screen2
    def plot(screen2, Strokes, lineplot, h, k):
        # filling the screen with the required GREEN colour
        screen2.fill((0, 175, 0))

        # plotting the boundaries for the Map
        global left, lower, upper, right
        left = pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 10, 1030])  # Left boundary
        lower = pygame.draw.rect(
            screen2, (0, 0, 0), [30, 1050, 1870, 10]
        )  # Lower boundary
        upper = pygame.draw.rect(
            screen2, (0, 0, 0), [30, 30, 1860, 10]
        )  # Upper boundary
        right = pygame.draw.rect(
            screen2, (0, 0, 0), [1890, 30, 10, 1020]
        )  # Right boundary

        # plotting the new Strokes counter from def game()
        stroke_text = Strokes_font.render(
            "Strokes : " + str(Strokes), True, (255, 255, 255)
        )
        screen2.blit(stroke_text, (880, 0))

        # drawing the obstacles for hole 1
        global Ob1, Ob2, Ob3, Ob4, mybox
        Ob1 = pygame.draw.rect(screen2, (0, 0, 0), (500, 390, 80, 300))

        Ob2 = pygame.draw.rect(screen2, (0, 0, 0), (750, 100, 300, 80))

        Ob3 = pygame.draw.rect(screen2, (0, 0, 0), (800, 750, 80, 300))

        Ob4 = pygame.draw.rect(screen2, (0, 0, 0), (1200, 450, 300, 300))

        global Ob_bounds
        Ob_bounds = obstacle_create(Ob1, Ob2, Ob3, Ob4)

        if condition == True:
            mybox = pygame.draw.rect(screen2, (150, 0, 150), (1050, 250, 150, 150))

        # screen2.blit(flag,(1740,570))

        pygame.draw.circle(screen2, (255, 255, 255), (ball.x, ball.y), 10)

        # drawing the hole at the right of the screen
        global hole
        hole = pygame.draw.circle(screen2, (0, 0, 0), (1770, 540), 20)
        pygame.draw.circle(screen2, tup, (ball.x, ball.y), Ball.radius())

        # drawing the line based on the first click or if the ball has fallen into the hole
        if lineplot == True and len(balls) == 1:
            line = pygame.draw.line(screen2, (255, 255, 255), (ball.x, ball.y), (h, k))

        # updating the display
        pygame.display.update()


# declaring a function play to initialise the game screen
def play(obj1, cursor1, Strokes1, user_text1):

    global obj, cursor, Strokes, user_text, tup
    obj = obj1
    cursor = cursor1
    Strokes = Strokes1
    user_text = user_text1

    global condition
    condition = True
    global Strokes_font
    Strokes_font = pygame.font.SysFont("Corbel", 40)
    global smallfont
    smallfont = pygame.font.SysFont("Corbel", 45)
    # declaring and setting all the required properties of the game screen
    screen2 = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    pygame.display.set_caption("MiniGolf!")

    # a variable done to check if the user has QUIT the program
    done = False

    global balls, ball
    balls = []
    t = (150, 540)

    ball, tup = Ball.plot(screen2, t, user_text, cursor)

    balls.append(ball)

    # initialising the counter variables count1 (to check for the initialising click on the screen by the user)
    count1 = 0

    # declaring a while loop to run until the user is not done
    while not done:

        # getting the position of the mouse to check if the user has clicked on the "X" button at the top of the screen
        mouse = pygame.mouse.get_pos()

        # initialising an event logger
        for event in pygame.event.get():

            # initialising count3 (to check for the complete cycle as described above)
            count3 = 0

            # as the count1 is at 0, we continuously plot the objects (except the line) on the game screen
            if count1 == 0:

                # declaring a variable to store the coordinate of the end point of the line temporarily
                ab = ball.x + 150

                # calling def plot() to plot all the required objects
                plot(screen2, Strokes, lineplot=False, h=ab, k=ball.y, colour="W")

                # raising the count1 to 1 if the mouse is clicked
                if event.type == pygame.MOUSEBUTTONDOWN:
                    count1 += 1

            else:
                # if the count3 is zero that means that the cycle is just starting, therefore we plot the line and start the game
                if count3 == 0:
                    ab = ball.x + 150
                    plot(screen2, Strokes, lineplot=True, h=ab, k=ball.y, colour="W")
                    count3 += 1

                    # calling the function def game() to start the game
                    game(screen2, balls, event)

                    # checking if the ball has fallen into the hole and calling def transition() by closing the game screen
                    if balls == []:
                        done = True
                        transition()
                        break

            # checking if the mouse is clicked on the "X" button on top and closing the game screen
            if event.type == pygame.MOUSEBUTTONDOWN:
                if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                    done = True

            # closing the game screen even if the user clicks on the "X" button from the taskbar
            if event.type == pygame.QUIT:
                done = True

        # checking if the mouse is hovered over the "X" button on top and changing the colour of the button to red
        if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
            plot(screen2, Strokes, lineplot=False, h=0, k=0)

        # updating the display after each iteration

        pygame.display.flip()
