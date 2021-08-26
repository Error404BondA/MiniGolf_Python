import pygame
from __levels__.setup import Ball
import math
import time
from __levels__.hole4_2 import hole4_2
from __levels__.hole4_3 import hole4_3
from __levels__.hole4_4 import hole4_4
import random
import os
import csv

pygame.mixer.init()
BALL_HIT_SOUND = pygame.mixer.Sound("Media\\BALL_HIT_SOUNDS.wav")
BALL_FALL_SOUND = pygame.mixer.Sound("Media\\BALL_FALL_SOUNDS.wav")

"""
For logic Refer - game.py documentation   
"""


def hole4_1(obj1, cursor1, Strokes1, user_text1):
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

    def A(ux, uy, ax, ay, case):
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

    def D(ux, uy, ax, ay, case):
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
        return ball, ux, uy, ax, ay

    def game(screen3, balls, event):

        global Strokes, ball, hole1, hole2, hole3

        L_H = [hole1, hole2, hole3]
        L_S = [
            "hole4_2",
            "hole4_2",
            "hole4_2",
            "hole4_3",
            "hole4_3",
            "hole4_3",
            "hole4_4",
            "hole4_4",
        ]

        v = 1
        theta = v / 150
        cos = math.cos(theta)
        sin = math.sin(theta)
        ph = ball.x + 150
        pk = ball.y
        count2 = 0

        while (event.type == pygame.KEYDOWN) and (event.key == pygame.K_d):
            if count2 == 0:

                ph -= v * sin
                pk += v * cos
                plot(screen3, Strokes, lineplot=True, h=ph, k=pk, colour="W")
                theta += v / 150
                cos = math.cos(theta)
                sin = math.sin(theta)

                for event1 in pygame.event.get():

                    if event1.type == pygame.KEYDOWN and event1.key == pygame.K_d:

                        count2 += 1
                        endph = ph
                        endpk = pk
                        plot(
                            screen3,
                            Strokes,
                            lineplot=True,
                            h=endph,
                            k=endpk,
                            colour="W",
                        )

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
                        break

                    if event1.type == pygame.QUIT:
                        pygame.quit()
                        break

            elif count2 == 1:
                for event2 in pygame.event.get():

                    if event2.type == pygame.MOUSEBUTTONDOWN:

                        t1 = time.time()

                        pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()

                        i = 1040
                        while True:
                            if i == 1040:
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = -0.25

                                k = 1
                            if i == 840:

                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = 0.25

                                k = 2

                            if k == 1:
                                pygame.draw.rect(
                                    screen3, (255, 0, 0), [5, i, 20, 1040 - i]
                                )
                                pygame.display.update()
                            if k == 2:
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.draw.rect(
                                    screen3, (255, 0, 0), [5, i, 20, 200 - (i - 840)]
                                )
                                pygame.display.update()

                            flag = 0
                            for event1 in pygame.event.get():
                                if event1.type == pygame.MOUSEBUTTONDOWN:
                                    BALL_HIT_SOUND.play()

                                    t2 = time.time()

                                    Strokes += 1

                                    T = t2 - t1
                                    u, a = Ball.move(T)

                                    sinendtheta = (tanendtheta) / (
                                        1 + (tanendtheta) ** 2
                                    ) ** (1 / 2)
                                    cosendtheta = (1) / (1 + (tanendtheta) ** 2) ** (
                                        1 / 2
                                    )
                                    uy = u * (sinendtheta)
                                    ux = u * (cosendtheta)
                                    ax = a * cosendtheta
                                    ay = a * sinendtheta

                                    while u > 0:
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
                                                if case == 4:
                                                    case = 1
                                                if case == 3:
                                                    case = 2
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

                                        if ball.colliderect(Ob5):
                                            if ball.colliderect(Ob5L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob5R):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob5U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob5D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob5U)
                                                    and ball.colliderect(Ob5L)
                                                )
                                                or (
                                                    ball.colliderect(Ob5U)
                                                    and ball.colliderect(Ob5R)
                                                )
                                                or (
                                                    ball.colliderect(Ob5D)
                                                    and ball.colliderect(Ob5L)
                                                )
                                                or (
                                                    ball.colliderect(Ob5D)
                                                    and ball.colliderect(Ob5R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob6):
                                            if ball.colliderect(Ob6L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob6R):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob6U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob6D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob6U)
                                                    and ball.colliderect(Ob6L)
                                                )
                                                or (
                                                    ball.colliderect(Ob6U)
                                                    and ball.colliderect(Ob6R)
                                                )
                                                or (
                                                    ball.colliderect(Ob6D)
                                                    and ball.colliderect(Ob6L)
                                                )
                                                or (
                                                    ball.colliderect(Ob6D)
                                                    and ball.colliderect(Ob6R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob7):
                                            if ball.colliderect(Ob7L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob7R):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob7U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob7D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob7U)
                                                    and ball.colliderect(Ob7L)
                                                )
                                                or (
                                                    ball.colliderect(Ob7U)
                                                    and ball.colliderect(Ob7R)
                                                )
                                                or (
                                                    ball.colliderect(Ob7D)
                                                    and ball.colliderect(Ob7L)
                                                )
                                                or (
                                                    ball.colliderect(Ob7D)
                                                    and ball.colliderect(Ob7R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(lower):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux -= ax
                                            uy += ay
                                        if ball.colliderect(upper):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax

                                        if ball.colliderect(right):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ax = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay

                                        if ball.colliderect(left):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay

                                        if not ball.colliderect(left):
                                            ball, ux, uy, ax, ay = D(
                                                ux, uy, ax, ay, case
                                            )

                                        plot(
                                            screen3,
                                            Strokes,
                                            lineplot=False,
                                            h=endph,
                                            k=endpk,
                                            colour="W",
                                        )

                                        for ia in L_H:
                                            if ball.colliderect(ia):
                                                BALL_FALL_SOUND.play()

                                                j = random.choice(L_S)
                                                if j == "hole4_2":

                                                    pygame.quit()
                                                    sql = (
                                                        "update data set"
                                                        " Current_Strokes = {}, Hole ="
                                                        " 'hole4_2' where Name = '{}'"
                                                        .format(
                                                            Strokes, user_text.strip()
                                                        )
                                                    )
                                                    cursor.execute(sql)
                                                    obj.commit()
                                                    hole4_2(
                                                        obj,
                                                        cursor,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                    done = True
                                                    flag = 1
                                                    break

                                                elif j == "hole4_3":

                                                    pygame.quit()
                                                    sql = (
                                                        "update data set"
                                                        " Current_Strokes = {}, Hole ="
                                                        " 'hole4_3' where Name = '{}'"
                                                        .format(
                                                            Strokes, user_text.strip()
                                                        )
                                                    )
                                                    cursor.execute(sql)
                                                    obj.commit()
                                                    hole4_3(
                                                        obj,
                                                        cursor,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                    done = True
                                                    flag = 1
                                                    break

                                                elif j == "hole4_4":

                                                    pygame.quit()
                                                    sql = (
                                                        "update data set"
                                                        " Current_Strokes = {}, Hole ="
                                                        " 'hole4_4' where Name = '{}'"
                                                        .format(
                                                            Strokes, user_text.strip()
                                                        )
                                                    )
                                                    cursor.execute(sql)
                                                    obj.commit()
                                                    hole4_4(
                                                        obj,
                                                        cursor,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                    flag = 1
                                                    break

                                        ux -= ax
                                        uy -= ay
                                        u -= a

                                    flag = 1
                                    count2 += 1
                            i += t
                            if flag == 1:
                                break

                    if event1.type == pygame.QUIT:
                        pygame.quit()
                        break
            else:
                break

        while (event.type == pygame.KEYDOWN) and (event.key == pygame.K_a):

            if count2 == 0:

                ph -= v * sin
                pk -= v * cos
                plot(screen3, Strokes, lineplot=True, h=ph, k=pk, colour="W")
                theta += v / 150
                cos = math.cos(theta)
                sin = math.sin(theta)

                for event1 in pygame.event.get():

                    if event1.type == pygame.KEYDOWN and event1.key == pygame.K_a:

                        count2 += 1
                        endph = ph
                        endpk = pk
                        plot(
                            screen3,
                            Strokes,
                            lineplot=True,
                            h=endph,
                            k=endpk,
                            colour="W",
                        )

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

                        pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()

                        i = 1040
                        while True:
                            if i == 1040:
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = -0.25

                                k = 1
                            if i == 840:

                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.display.update()
                                t = 0.25

                                k = 2

                            if k == 1:
                                pygame.draw.rect(
                                    screen3, (255, 0, 0), [5, i, 20, 1040 - i]
                                )
                                pygame.display.update()
                            if k == 2:
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                                pygame.draw.rect(
                                    screen3, (255, 0, 0), [5, i, 20, 200 - (i - 840)]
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
                                    cosendtheta = (1) / (1 + (tanendtheta) ** 2) ** (
                                        1 / 2
                                    )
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

                                        if ball.colliderect(Ob5):
                                            if ball.colliderect(Ob5L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob5R):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob5U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob5D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob5U)
                                                    and ball.colliderect(Ob5L)
                                                )
                                                or (
                                                    ball.colliderect(Ob5U)
                                                    and ball.colliderect(Ob5R)
                                                )
                                                or (
                                                    ball.colliderect(Ob5D)
                                                    and ball.colliderect(Ob5L)
                                                )
                                                or (
                                                    ball.colliderect(Ob5D)
                                                    and ball.colliderect(Ob5R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob6):
                                            if ball.colliderect(Ob6L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob6R):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob6U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob6D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob6U)
                                                    and ball.colliderect(Ob6L)
                                                )
                                                or (
                                                    ball.colliderect(Ob6U)
                                                    and ball.colliderect(Ob6R)
                                                )
                                                or (
                                                    ball.colliderect(Ob6D)
                                                    and ball.colliderect(Ob6L)
                                                )
                                                or (
                                                    ball.colliderect(Ob6D)
                                                    and ball.colliderect(Ob6R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob7):
                                            if ball.colliderect(Ob7L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob7R):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob7U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob7D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob7U)
                                                    and ball.colliderect(Ob7L)
                                                )
                                                or (
                                                    ball.colliderect(Ob7U)
                                                    and ball.colliderect(Ob7R)
                                                )
                                                or (
                                                    ball.colliderect(Ob7D)
                                                    and ball.colliderect(Ob7L)
                                                )
                                                or (
                                                    ball.colliderect(Ob7D)
                                                    and ball.colliderect(Ob7R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(lower):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux -= ax
                                            uy += ay
                                        if ball.colliderect(upper):
                                            uy = -uy
                                            ay = -ay
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            uy += ay
                                            ux -= ax

                                        if ball.colliderect(right):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ax = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay

                                        if ball.colliderect(left):
                                            ux = -ux
                                            ax = -ax
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                            ux += ax
                                            uy -= ay

                                        if not ball.colliderect(left):
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                        plot(
                                            screen3,
                                            Strokes,
                                            lineplot=False,
                                            h=endph,
                                            k=endpk,
                                            colour="W",
                                        )

                                        for ia in L_H:
                                            if ball.colliderect(ia):
                                                BALL_FALL_SOUND.play()

                                                j = random.choice(L_S)
                                                if j == "hole4_2":

                                                    pygame.quit()
                                                    sql = (
                                                        "update data set"
                                                        " Current_Strokes = {}, Hole ="
                                                        " 'hole4_2' where Name = '{}'"
                                                        .format(
                                                            Strokes, user_text.strip()
                                                        )
                                                    )
                                                    cursor.execute(sql)
                                                    obj.commit()
                                                    hole4_2(
                                                        obj,
                                                        cursor,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                    done = True
                                                    flag = 1
                                                    break

                                                elif j == "hole4_3":

                                                    pygame.quit()
                                                    sql = (
                                                        "update data set"
                                                        " Current_Strokes = {}, Hole ="
                                                        " 'hole4_3' where Name = '{}'"
                                                        .format(
                                                            Strokes, user_text.strip()
                                                        )
                                                    )
                                                    cursor.execute(sql)
                                                    obj.commit()
                                                    hole4_3(
                                                        obj,
                                                        cursor,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                    done = True
                                                    flag = 1
                                                    break

                                                elif j == "hole4_4":

                                                    pygame.quit()
                                                    sql = (
                                                        "update data set"
                                                        " Current_Strokes = {}, Hole ="
                                                        " 'hole4_4' where Name = '{}'"
                                                        .format(
                                                            Strokes, user_text.strip()
                                                        )
                                                    )
                                                    cursor.execute(sql)
                                                    obj.commit()
                                                    hole4_4(
                                                        obj,
                                                        cursor,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                    flag = 1
                                                    break

                                        ux -= ax
                                        uy -= ay
                                        u -= a

                                    flag = 1
                                    count2 += 1
                            i += t
                            if flag == 1:
                                break

                    if event1.type == pygame.QUIT:
                        pygame.quit()
                        break
            else:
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

        level_displayer = Strokes_font.render(
            "Level :- Level 4.1", True, (255, 255, 255)
        )
        screen3.blit(level_displayer, (30, 0))

        if colour == "R":
            text3 = smallfont.render("X", True, (255, 0, 0))
            screen3.blit(text3, (1880, 0))
        if colour == "W":
            text3 = smallfont.render("X", True, (255, 255, 255))
            screen3.blit(text3, (1880, 0))

        # obstacles for hole 3
        global Ob1, Ob2, Ob3, Ob4, Ob1U, Ob1D, Ob1L, Ob1R, Ob2U, Ob2D, Ob2L, Ob2R, Ob3U, Ob3D, Ob3L, Ob3R, Ob4U, Ob4D, Ob4L, Ob4R
        global Ob5, Ob6, Ob7, Ob5U, Ob5D, Ob5R, Ob5L, Ob6U, Ob6D, Ob6L, Ob6R, Ob7U, Ob7D, Ob7L, Ob7R

        Ob1 = pygame.draw.rect(screen3, (0, 0, 0), (640, 150, 290, 20))  # leftmost
        Ob1U = pygame.Rect(640, 150, 290, 5)
        Ob1D = pygame.Rect(640, 170, 290, 5)
        Ob1L = pygame.Rect(640, 150, 20, 20)
        Ob1R = pygame.Rect(930, 150, 20, 20)

        Ob2 = pygame.draw.rect(screen3, (0, 0, 0), (940, 220, 20, 140))  # 2nd from left
        Ob2U = pygame.Rect(940, 220, 20, 20)
        Ob2D = pygame.Rect(940, 360, 20, 20)
        Ob2L = pygame.Rect(940, 220, 5, 140)
        Ob2R = pygame.Rect(960, 220, 5, 140)

        Ob3 = pygame.draw.rect(
            screen3, (0, 0, 0), (640, 410, 290, 20)
        )  # 2nd from right
        Ob3U = pygame.Rect(640, 410, 290, 5)
        Ob3D = pygame.Rect(640, 430, 290, 5)
        Ob3L = pygame.Rect(640, 410, 20, 20)
        Ob3R = pygame.Rect(930, 410, 20, 20)

        Ob4 = pygame.draw.rect(screen3, (0, 0, 0), (940, 480, 20, 140))  # Rightmost
        Ob4U = pygame.Rect(940, 480, 20, 20)
        Ob4D = pygame.Rect(940, 620, 20, 20)
        Ob4L = pygame.Rect(940, 480, 5, 140)
        Ob4R = pygame.Rect(960, 480, 5, 140)

        Ob5 = pygame.draw.rect(screen3, (0, 0, 0), (640, 670, 290, 20))  # Rightmost
        Ob5U = pygame.Rect(640, 670, 290, 5)
        Ob5D = pygame.Rect(640, 690, 290, 5)
        Ob5L = pygame.Rect(640, 670, 20, 20)
        Ob5R = pygame.Rect(930, 670, 20, 20)

        Ob6 = pygame.draw.rect(screen3, (0, 0, 0), (940, 740, 20, 140))  # Rightmost
        Ob6U = pygame.Rect(940, 740, 20, 20)
        Ob6D = pygame.Rect(940, 880, 20, 20)
        Ob6L = pygame.Rect(940, 740, 5, 140)
        Ob6R = pygame.Rect(960, 740, 5, 140)

        Ob7 = pygame.draw.rect(screen3, (0, 0, 0), (640, 930, 290, 20))  # Rightmost
        Ob7U = pygame.Rect(640, 930, 290, 5)
        Ob7D = pygame.Rect(640, 950, 290, 5)
        Ob7L = pygame.Rect(640, 930, 20, 20)
        Ob7R = pygame.Rect(930, 930, 20, 20)

        # screen2.blit(flag,(1740,570))

        pygame.draw.circle(screen3, tup, (ball.x, ball.y), Ball.radius())

        global hole1, hole2, hole3
        hole1 = pygame.draw.circle(screen3, (0, 0, 0), (1540, 360), 20)

        hole2 = pygame.draw.circle(screen3, (0, 0, 0), (1630, 540), 20)

        hole3 = pygame.draw.circle(screen3, (0, 0, 0), (1540, 720), 20)

        if (lineplot == True) and len(balls) == 1:
            line = pygame.draw.line(screen3, (255, 255, 255), (ball.x, ball.y), (h, k))

        pygame.display.update()

    def play():
        screen3 = pygame.display.set_mode()

        pygame.display.toggle_fullscreen()

        pygame.display.set_caption("MiniGolf!")

        done = False

        global ball
        t = (150, 540)
        ball = Ball.plot(screen3, t, user_text, cursor)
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

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                        done = True

                if event.type == pygame.QUIT:
                    done = True
            if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                plot(screen3, Strokes, lineplot=False, h=0, k=0, colour="R")
        pygame.quit()

    play()
