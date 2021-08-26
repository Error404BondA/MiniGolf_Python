# imports
import time
import math
from __levels__.hole2 import hole2
from __levels__.setup import Ball
import pygame
import csv
import random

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
def A(ux, uy, ax, ay, case):

    """
    When the key A is pressed, moving the ball along the direction set by the User(all angles are taken in the direction of rotation of the line)
    case 1 => when the line makes an angle between 0 to 90 degrees with the horizontal
    case 2 => when the line makes an angle between 90 and 180 degrees with the horizontal
    case 3 => when the line makes an angle between 180 and 270 degrees with the horizontal
    case 4 (else case) => when the line makes an angle 270 and 360 degrees with the horizontal

    Then we change the x and y coordinates of the ball accordingly
    """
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


def D(ux, uy, ax, ay, case):

    """
    When the key D is pressed, moving the ball along the direction set by the User(all angles are taken in the direction of rotation of the line)
    case 1 => when the line makes an angle between 0 to 90 degrees with the horizontal
    case 2 => when the line makes an angle between 90 and 180 degrees with the horizontal
    case 3 => when the line makes an angle between 180 and 270 degrees with the horizontal
    case 4 (else case) = > when the line makes an angle 270 and 360 degrees with the horizontal

    Then we change the x and y coordinates of the ball accordingly
    """
    if case == 1:
        ball.x += ux - ax / 2
        ball.y += uy - ay / 2

    elif case == 2:
        ball.x -= ux - ax / 2
        ball.y += uy - ay / 2

    elif case == 3:
        ball.x -= ux - ax / 2
        ball.y -= uy - ay / 2

    else:
        ball.x += ux - ax / 2
        ball.y -= uy - ay / 2

    # returning the changed values to def game()
    return ball, ux, uy, ax, ay


def game(screen2, balls, event):

    # making the variable Strokes global
    global Strokes, condition

    # declaring a variable v to set the speed of the line around the centre of the ball
    v = 1

    # declaring a variable theta which is the angle it moves by in 1s
    theta = v / 150

    # storing the cosine and the sine of the angle to split the velocity of the tip of the line into two components v*sin(theta) and v*cos(theta)
    cos = math.cos(theta)
    sin = math.sin(theta)

    # the changing end point of the line plotted is given by ph and pk which readily changes according to the velocity at that point
    ph = ball.x + 150
    pk = ball.y

    # a counter variable count2 to count the number of times the user presses the button "D" or "A"
    count2 = 0

    # checking for KEYDOWN event and taking the keypressed(K_d)
    while (event.type == pygame.KEYDOWN) and (event.key == pygame.K_d):

        # if the user presses the button once we raise the count by 1 and then this serves as an exit sequence from rotating the line around the centre of the ball
        # DIRECTION SETTER
        if count2 == 0:

            # changing the values of the end points of the line ph and pk and calling the function def plot() to plot the new position of the line
            ph -= v * sin
            pk += v * cos
            plot(screen2, Strokes, lineplot=True, h=ph, k=pk, colour="W")

            # changing the value of theta as per the series (1/150),(2/150),(3/150) ....
            theta += v / 150

            # readily calulating the new values of cosine and sine of the new angle made by the line with the horizontal
            cos = math.cos(theta)
            sin = math.sin(theta)

            # initialising another event logger to get the second keypress by the user which indicates that the direction is set and the ball is now ready to move
            for event1 in pygame.event.get():

                # checking for the KEYDOWN event and checking the keypressed(K_d)
                if event1.type == pygame.KEYDOWN and event1.key == pygame.K_d:

                    # raising the count by 1
                    count2 += 1

                    # extracting the values of the last endpoint of the line i.e. endph and endpk and plotting the line at that position
                    endph = ph
                    endpk = pk
                    plot(screen2, Strokes, lineplot=True, h=endph, k=endpk, colour="W")

                    # setting the cases according to the nature of the endph and endpk with respect to the centre of the ball(all the cases are documented under def A() and def D())
                    # calculating tan theta which is the slope of the line w.r.t the horizontal and storing it in tanendtheta
                    if endph > ball.x and endpk > ball.y:
                        tanendtheta = (endpk - ball.y) / (endph - ball.x)
                        case = 1

                    elif endph < ball.x and endpk > ball.y:
                        tanendtheta = (endpk - ball.y) / (ball.x - endph)
                        case = 2

                    elif endph < ball.x and endpk < ball.y:
                        tanendtheta = (ball.y - endpk) / (ball.x - endph)
                        case = 3

                    else:
                        tanendtheta = (ball.y - endpk) / (endph - ball.x)
                        case = 4

                    # breaking out of the loop as it has served its function
                    break

                # closing the game even if the user clicks on the "X" button in between the game
                if event1.type == pygame.QUIT:
                    pygame.quit()
                    break

        # checking if the user has exited out of the DIRECTION SETTER
        elif count2 == 1:
            # initialising another event logger to set the power of the shot
            for event2 in pygame.event.get():

                if event2.type == pygame.MOUSEBUTTONDOWN:

                    # recording the first time interval
                    t1 = time.time()

                    # plotting the power bar
                    pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                    pygame.display.update()

                    # initialisiing the iterator
                    i = 1040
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

                        # a flag variable to detect the second mouse click
                        flag = 0

                        # initialising an event logger for the second MOUSEBUTTONDOWN event
                        for event1 in pygame.event.get():
                            if event1.type == pygame.MOUSEBUTTONDOWN:
                                BALL_HIT_SOUND.play()

                                # recording the time when the second click happens
                                t2 = time.time()

                                # raising the Strokes varible by 1 to display it on the screen
                                Strokes += 1

                                # taking the time interval between two clicks from t2 and t1
                                T = t2 - t1

                                # setting the deceleration and the initial velocity of the ball from the different cases under Ball.move() from class Ball
                                u, a = Ball.move(T)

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

                                    if ball.colliderect(Ob1):
                                        if ball.colliderect(Ob1L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob1R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob1U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob1D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob1U)
                                                and ball.colliderect(Ob1L)
                                            )
                                            or (
                                                ball.colliderect(Ob1U)
                                                and ball.colliderect(Ob1R)
                                            )
                                            or (
                                                ball.colliderect(Ob1D)
                                                and ball.colliderect(Ob1L)
                                            )
                                            or (
                                                ball.colliderect(Ob1D)
                                                and ball.colliderect(Ob1R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(Ob2):
                                        if ball.colliderect(Ob2L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob2R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob2U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob2D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob2U)
                                                and ball.colliderect(Ob2L)
                                            )
                                            or (
                                                ball.colliderect(Ob2U)
                                                and ball.colliderect(Ob2R)
                                            )
                                            or (
                                                ball.colliderect(Ob2D)
                                                and ball.colliderect(Ob2L)
                                            )
                                            or (
                                                ball.colliderect(Ob2D)
                                                and ball.colliderect(Ob2R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(Ob3):
                                        if ball.colliderect(Ob3L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob3R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob3U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob3D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob3U)
                                                and ball.colliderect(Ob3L)
                                            )
                                            or (
                                                ball.colliderect(Ob3U)
                                                and ball.colliderect(Ob3R)
                                            )
                                            or (
                                                ball.colliderect(Ob3D)
                                                and ball.colliderect(Ob3L)
                                            )
                                            or (
                                                ball.colliderect(Ob3D)
                                                and ball.colliderect(Ob3R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(Ob4):
                                        if ball.colliderect(Ob4L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob4R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob4U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob4D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob4U)
                                                and ball.colliderect(Ob4L)
                                            )
                                            or (
                                                ball.colliderect(Ob4U)
                                                and ball.colliderect(Ob4R)
                                            )
                                            or (
                                                ball.colliderect(Ob4D)
                                                and ball.colliderect(Ob4L)
                                            )
                                            or (
                                                ball.colliderect(Ob4D)
                                                and ball.colliderect(Ob4R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(lower):
                                        uy = -uy
                                        ay = -ay
                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)

                                        uy += ay
                                        ux -= ax

                                    if ball.colliderect(upper):
                                        uy = -uy
                                        ay = -ay
                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)

                                        uy += ay
                                        ux -= ax

                                    if ball.colliderect(right):
                                        ux = -ux
                                        ax = -ax
                                        ball, ux, uy, ax, ax = D(ux, uy, ax, ay, case)

                                        ux += ax
                                        uy -= ay

                                    if ball.colliderect(left):
                                        ux = -ux
                                        ax = -ax
                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)

                                        ux += ax
                                        uy -= ay
                                    else:
                                        ball, ux, uy, ax, ay = D(ux, uy, ax, ay, case)

                                    # plotting the new coordinates of the ball from def plot()
                                    plot(
                                        screen2,
                                        Strokes,
                                        lineplot=False,
                                        h=endph,
                                        k=endpk,
                                        colour="W",
                                    )

                                    # checking if the ball has fallen into the hole
                                    if ball.colliderect(hole):
                                        BALL_FALL_SOUND.play()
                                        sql = (
                                            "update data set Current_Strokes = {}, Hole"
                                            " = 'hole2' where Name = '{}'".format(
                                                Strokes, user_text.strip()
                                            )
                                        )
                                        cursor.execute(sql)
                                        obj.commit()
                                        hole2(obj, cursor, Strokes, user_text.strip())
                                        # clearing the list balls i.e. removing the element ball from the list balls
                                        balls.clear()
                                        break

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

                                # changing the flag to 1 for exitting out of the loop
                                flag = 1

                                # raising count2 to signify that one cycle of direction setting and shooting is done
                                count2 += 1

                        # changing the iterator for the next iteration
                        i = i + t

                        # checking if the second click is done
                        if flag == 1:
                            break

                # to check if the user has clicked on the "X" button from the taskbar
                if event1.type == pygame.QUIT:
                    pygame.quit()
                    break

        # exitting out of the while loop when count2 becomes 3
        else:
            break

    # same logic as for keypress(K_d)
    while (event.type == pygame.KEYDOWN) and (event.key == pygame.K_a):

        if count2 == 0:

            ph -= v * sin
            pk -= v * cos
            plot(screen2, Strokes, lineplot=True, h=ph, k=pk, colour="W")
            theta += v / 150
            cos = math.cos(theta)
            sin = math.sin(theta)

            for event1 in pygame.event.get():

                if event1.type == pygame.KEYDOWN and event1.key == pygame.K_a:

                    count2 += 1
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

                    else:
                        tanendtheta = (endpk - ball.y) / (endph - ball.x)
                        case = 4
                    break

                if event1.type == pygame.QUIT:
                    pygame.quit()
                    break

        elif count2 == 1:

            for event2 in pygame.event.get():

                if event2.type == pygame.MOUSEBUTTONDOWN:

                    t1 = time.time()
                    pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                    pygame.display.update()
                    i = 1040
                    while True:
                        if i == 1040:
                            pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                            pygame.display.update()
                            t = -0.25
                            k = 1
                        if i == 840:
                            pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                            pygame.display.update()
                            t = 0.25
                            k = 2
                        if k == 1:
                            pygame.draw.rect(screen2, (255, 0, 0), [5, i, 20, 1040 - i])
                            pygame.display.update()
                        if k == 2:
                            pygame.draw.rect(screen2, (0, 0, 0), [5, 840, 20, 200])
                            pygame.draw.rect(
                                screen2, (255, 0, 0), [5, i, 20, 200 - (i - 840)]
                            )
                            pygame.display.update()
                        flag = 0
                        for event1 in pygame.event.get():

                            if event1.type == pygame.MOUSEBUTTONDOWN:

                                BALL_HIT_SOUND.play()
                                t2 = time.time()
                                T = t2 - t1

                                Strokes += 1

                                u, a = Ball.move(T)

                                sinendtheta = (tanendtheta) / (
                                    1 + (tanendtheta) ** 2
                                ) ** (1 / 2)
                                cosendtheta = (1) / (1 + (tanendtheta) ** 2) ** (1 / 2)
                                ux = u * cosendtheta
                                uy = u * sinendtheta
                                ax = a * cosendtheta
                                ay = a * sinendtheta

                                while u > 0:

                                    if ball.colliderect(Ob1):
                                        if ball.colliderect(Ob1L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob1R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob1U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob1D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob1U)
                                                and ball.colliderect(Ob1L)
                                            )
                                            or (
                                                ball.colliderect(Ob1U)
                                                and ball.colliderect(Ob1R)
                                            )
                                            or (
                                                ball.colliderect(Ob1D)
                                                and ball.colliderect(Ob1L)
                                            )
                                            or (
                                                ball.colliderect(Ob1D)
                                                and ball.colliderect(Ob1R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(Ob2):
                                        if ball.colliderect(Ob2L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob2R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob2U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob2D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob2U)
                                                and ball.colliderect(Ob2L)
                                            )
                                            or (
                                                ball.colliderect(Ob2U)
                                                and ball.colliderect(Ob2R)
                                            )
                                            or (
                                                ball.colliderect(Ob2D)
                                                and ball.colliderect(Ob2L)
                                            )
                                            or (
                                                ball.colliderect(Ob2D)
                                                and ball.colliderect(Ob2R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(Ob3):
                                        if ball.colliderect(Ob3L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob3R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob3U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob3D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob3U)
                                                and ball.colliderect(Ob3L)
                                            )
                                            or (
                                                ball.colliderect(Ob3U)
                                                and ball.colliderect(Ob3R)
                                            )
                                            or (
                                                ball.colliderect(Ob3D)
                                                and ball.colliderect(Ob3L)
                                            )
                                            or (
                                                ball.colliderect(Ob3D)
                                                and ball.colliderect(Ob3R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(Ob4):
                                        if ball.colliderect(Ob4L):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob4R):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay
                                        if ball.colliderect(Ob4U):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if ball.colliderect(Ob4D):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax
                                        if (
                                            (
                                                ball.colliderect(Ob4U)
                                                and ball.colliderect(Ob4L)
                                            )
                                            or (
                                                ball.colliderect(Ob4U)
                                                and ball.colliderect(Ob4R)
                                            )
                                            or (
                                                ball.colliderect(Ob4D)
                                                and ball.colliderect(Ob4L)
                                            )
                                            or (
                                                ball.colliderect(Ob4D)
                                                and ball.colliderect(Ob4R)
                                            )
                                        ):
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                    if ball.colliderect(lower):
                                        uy = -uy
                                        ay = -ay
                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)

                                        uy += ay
                                        ux -= ax

                                    if ball.colliderect(upper):
                                        uy = -uy
                                        ay = -ay
                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)

                                        uy += ay
                                        ux -= ax

                                    if ball.colliderect(right):
                                        ux = -ux
                                        ax = -ax
                                        ball, ux, uy, ax, ax = A(ux, uy, ax, ay, case)

                                        ux += ax
                                        uy -= ay

                                    if ball.colliderect(left):
                                        ux = -ux
                                        ax = -ax
                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)

                                        ux += ax
                                        uy -= ay
                                    else:
                                        ball, ux, uy, ax, ay = A(ux, uy, ax, ay, case)

                                    plot(
                                        screen2,
                                        Strokes,
                                        lineplot=False,
                                        h=endph,
                                        k=endpk,
                                        colour="W",
                                    )

                                    if ball.colliderect(hole):
                                        BALL_FALL_SOUND.play()
                                        sql = (
                                            "update data set Current_Strokes = {}, Hole"
                                            " = 'hole2' where Name = '{}'".format(
                                                Strokes, user_text.strip()
                                            )
                                        )
                                        cursor.execute(sql)
                                        obj.commit()
                                        hole2(obj, cursor, Strokes, user_text.strip())
                                        balls.clear()
                                        break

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

                                    ux -= ax
                                    uy -= ay
                                    u -= a

                                count2 += 1
                                flag = 1
                        i += t
                        if flag == 1:
                            break

                if event1.type == pygame.QUIT:
                    pygame.quit()
                    break
        else:
            break


# declaring a function plot which plots the required obstacles, ball, etc. on screen2
def plot(screen2, Strokes, lineplot, h, k, colour):

    # filling the screen with the required GREEN colour
    screen2.fill((0, 175, 0))

    # plotting the boundaries for the Map
    global left, lower, upper, right
    left = pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 10, 1030])  # Left boundary
    lower = pygame.draw.rect(screen2, (0, 0, 0), [30, 1050, 1870, 10])  # Lower boundary
    upper = pygame.draw.rect(screen2, (0, 0, 0), [30, 30, 1860, 10])  # Upper boundary
    right = pygame.draw.rect(screen2, (0, 0, 0), [1890, 30, 10, 1020])  # Right boundary

    # plotting the new Strokes counter from def game()
    stroke_text = Strokes_font.render(
        "Strokes : " + str(Strokes), True, (255, 255, 255)
    )
    screen2.blit(stroke_text, (880, 0))

    # drawing the "X" button at the top-right of the screen based on the colour required given by def play()
    if colour == "R":
        text3 = smallfont.render("X", True, (255, 0, 0))
        screen2.blit(text3, (1880, 0))
    if colour == "W":
        text3 = smallfont.render("X", True, (255, 255, 255))
        screen2.blit(text3, (1880, 0))

    # drawing the obstacles for hole 1
    global Ob1, Ob2, Ob3, Ob4, Ob1U, Ob1D, Ob1L, Ob1R, Ob2U, Ob2D, Ob2L, Ob2R, Ob3U, Ob3D, Ob3L, Ob3R, Ob4U, Ob4D, Ob4L, Ob4R, mybox
    Ob1 = pygame.draw.rect(screen2, (0, 0, 0), (500, 390, 80, 300))
    Ob1U = pygame.Rect(500, 390, 80, 20)
    Ob1D = pygame.Rect(500, 690, 80, 20)
    Ob1L = pygame.Rect(500, 390, 20, 300)
    Ob1R = pygame.Rect(580, 390, 20, 300)

    Ob2 = pygame.draw.rect(screen2, (0, 0, 0), (750, 100, 300, 80))
    Ob2U = pygame.Rect(750, 100, 300, 20)
    Ob2D = pygame.Rect(750, 190, 300, 20)
    Ob2L = pygame.Rect(750, 100, 20, 80)
    Ob2R = pygame.Rect(1050, 100, 20, 80)

    Ob3 = pygame.draw.rect(screen2, (0, 0, 0), (800, 750, 80, 300))
    Ob3U = pygame.Rect(800, 750, 80, 20)
    Ob3D = pygame.Rect(800, 1050, 80, 20)
    Ob3L = pygame.Rect(800, 750, 20, 300)
    Ob3R = pygame.Rect(880, 750, 20, 300)

    Ob4 = pygame.draw.rect(screen2, (0, 0, 0), (1200, 450, 300, 300))
    Ob4U = pygame.Rect(1200, 450, 300, 20)
    Ob4D = pygame.Rect(1200, 750, 300, 20)
    Ob4L = pygame.Rect(1200, 450, 20, 300)
    Ob4R = pygame.Rect(1500, 450, 20, 300)

    if condition == True:
        mybox = pygame.draw.rect(screen2, (150, 0, 150), (1050, 250, 150, 150))

    # screen2.blit(flag,(1740,570))

    pygame.draw.circle(screen2, (255, 255, 255), (ball.x, ball.y), 10)

    # drawing the hole at the right of the screen
    global hole
    hole = pygame.draw.circle(screen2, (0, 0, 0), (1770, 540), 20)

    # drawing the line based on the first click or if the ball has fallen into the hole
    if lineplot == True and len(balls) == 1:
        line = pygame.draw.line(screen2, (255, 255, 255), (ball.x, ball.y), (h, k))

    # updating the display
    pygame.display.update()


# declaring a function play to initialise the game screen
def play(obj1, cursor1, Strokes1, user_text1):
    global obj, cursor, Strokes, user_text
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

<<<<<<< HEAD



    global balls, ball
    balls = []
    t = (150, 540)
    ball,T = Ball.plot(screen2, t, user_text, cursor)

=======
    global ball, balls
    balls = []
    t = (150, 540)
    ball = Ball.plot(screen2, t, user_text, cursor)
>>>>>>> 76a00561462f4a92803339e64dc21117ad9847b9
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
            plot(screen2, Strokes, lineplot=False, h=0, k=0, colour="R")


        #updating the display after each iteration

        # updating the display after each iteration

        pygame.display.flip()
