import pygame
from __levels__.setup import Ball
import math
import time
from __levels__.hole4_3 import hole4_3
import os
import csv

pygame.mixer.init()
BALL_HIT_SOUND = pygame.mixer.Sound("Media\\BALL_HIT_SOUNDS.wav")
BALL_FALL_SOUND = pygame.mixer.Sound("Media\\BALL_FALL_SOUNDS.wav")

"""
For logic Refer - game.py documentation
"""


def hole4_2(obj1, cursor1, Strokes1, user_text1):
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

        global ball
        v = 1
        theta = v / 150
        cos = math.cos(theta)
        sin = math.sin(theta)
        ph = ball.x + 150
        pk = ball.y
        count2 = 0

        pygame.display.update()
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
                plot(screen3, Strokes, lineplot=True, h=endph, k=endpk, colour="W")
                pygame.display.update()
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
                                pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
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

                                        if ball.colliderect(hole):

                                            sql = (
                                                "update data set Current_Strokes ="
                                                " {},Hole = 'hole4_3' where Name = '{}'"
                                                .format(Strokes, user_text.strip())
                                            )
                                            cursor.execute(sql)
                                            obj.commit()
                                            pygame.quit()
                                            hole4_3(
                                                obj, cursor, Strokes, user_text.strip()
                                            )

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

                plot(screen3, Strokes, lineplot=True, h=endph, k=endpk, colour="W")
                pygame.display.update()
                for event2 in pygame.event.get():

                    if event2.type == pygame.MOUSEBUTTONDOWN:

                        t1 = time.time()

                        pygame.draw.rect(screen3, (0, 0, 0), [5, 840, 20, 200])
                        pygame.display.update()

                        i = 1040
                        while True:

                            pygame.display.update()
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

                                pygame.draw.rect(
                                    screen3, (255, 0, 0), [5, i, 20, 200 - (i - 840)]
                                )
                                pygame.display.update()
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

                                        else:
                                            ball, ux, uy, ax, ay = A(
                                                ux, uy, ax, ay, case
                                            )

                                        if ball.colliderect(hole):

                                            sql = (
                                                "update data set Current_Strokes ="
                                                " {},Hole = 'hole4_3' where Name = '{}'"
                                                .format(Strokes, user_text.strip())
                                            )
                                            cursor.execute(sql)
                                            obj.commit()
                                            pygame.quit()
                                            hole4_3(
                                                obj, cursor, Strokes, user_text.strip()
                                            )

                                        plot(
                                            screen3,
                                            Strokes,
                                            lineplot=False,
                                            h=endph,
                                            k=endpk,
                                            colour="W",
                                        )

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
            "Level :- Level 4.2", True, (255, 255, 255)
        )
        screen3.blit(level_displayer, (30, 0))

        if colour == "R":
            text3 = smallfont.render("X", True, (255, 0, 0))
            screen3.blit(text3, (1880, 0))
        if colour == "W":
            text3 = smallfont.render("X", True, (255, 255, 255))
            screen3.blit(text3, (1880, 0))

        # obstacles for hole 3
        global Ob1, Ob2, Ob1U, Ob1D, Ob1L, Ob1R, Ob2U, Ob2D, Ob2L, Ob2R, Ob3, Ob3R, Ob3U, Ob3L, Ob3D, Ob4, Ob4L, Ob4R, Ob4U, Ob4D

        Ob1 = pygame.draw.rect(screen3, (0, 0, 0), (830, 495, 30, 565))  # left vertical

        Ob1U = pygame.Rect(830, 495, 1240, 20)
        Ob1D = pygame.Rect(830, 1030, 1240, 20)
        Ob1L = pygame.Rect(830, 495, 20, 565)
        Ob1R = pygame.Rect(860, 495, 20, 565)

        Ob2 = pygame.draw.rect(
            screen3, (0, 0, 0), (860, 495, 100, 20)
        )  # left horizontal

        Ob2U = pygame.Rect(860, 495, 100, 5)
        Ob2D = pygame.Rect(860, 515, 100, 5)
        Ob2L = pygame.Rect(860, 495, 5, 20)
        Ob2R = pygame.Rect(960, 495, 5, 20)

        Ob3 = pygame.draw.rect(
            screen3, (0, 0, 0), (1060, 40, 30, 545)
        )  # right vertical

        Ob3U = pygame.Rect(1060, 40, 30, 5)
        Ob3D = pygame.Rect(1060, 585, 30, 5)
        Ob3L = pygame.Rect(1060, 40, 5, 545)
        Ob3R = pygame.Rect(1360, 40, 5, 545)

        Ob4 = pygame.draw.rect(
            screen3, (0, 0, 0), (960, 565, 100, 20)
        )  # right horizontal

        Ob4U = pygame.Rect(960, 565, 100, 5)
        Ob4D = pygame.Rect(960, 585, 100, 5)
        Ob4L = pygame.Rect(960, 565, 5, 20)
        Ob4R = pygame.Rect(1060, 565, 5, 20)

        global hole
        hole = pygame.draw.circle(screen3, (0, 0, 0), (1770, 540), 20)

        # screen2.blit(flag,(1740,570))

        pygame.draw.circle(screen3, tup, (ball.x, ball.y), Ball.radius())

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
        cond = False
        while not done:

            mouse = pygame.mouse.get_pos()
            for event in pygame.event.get():
                count3 = 0
                if count1 == 0:

                    ab = ball.x + 150

                    cond = False
                    plot(screen3, Strokes, lineplot=cond, h=ab, k=ball.y, colour="W")
                    pygame.display.update()

                    if event.type == pygame.MOUSEBUTTONDOWN:

                        count1 += 1
                else:
                    if count3 == 0:

                        ab = ball.x + 150
                        cond = True
                        plot(
                            screen3, Strokes, lineplot=cond, h=ab, k=ball.y, colour="W"
                        )
                        pygame.display.update()
                        count3 += 1

                        game(screen3, balls, event)

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                        done = True

                if event.type == pygame.QUIT:
                    done = True

            plot(screen3, Strokes, lineplot=cond, h=ball.x + 150, k=ball.y, colour="W")
            pygame.display.update()
            if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                plot(screen3, Strokes, lineplot=False, h=0, k=0, colour="R")
        pygame.quit()

    play()
