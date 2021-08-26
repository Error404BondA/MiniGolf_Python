import pygame
from __levels__.setup import Ball
import math
import time
import os
import csv
import random

pygame.mixer.init()
BALL_HIT_SOUND = pygame.mixer.Sound("Media\\BALL_HIT_SOUNDS.wav")
BALL_FALL_SOUND = pygame.mixer.Sound("Media\\BALL_FALL_SOUNDS.wav")

P = [(150, 540), (1770, 540)]


"""
For logic Refer - game.py documentation
"""


def hole4_4(obj1, cursor1, Strokes1, user_text1):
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

        global Strokes, ball, condition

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
                                                    ball.colliderect(Ob4D)
                                                    and ball.colliderect(Ob4R)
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
                                            if ball.colliderect(Ob7L):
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

                                        if ball.colliderect(Ob8):
                                            if ball.colliderect(Ob8L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob8L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob8U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob8D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob8U)
                                                    and ball.colliderect(Ob8L)
                                                )
                                                or (
                                                    ball.colliderect(Ob8U)
                                                    and ball.colliderect(Ob8R)
                                                )
                                                or (
                                                    ball.colliderect(Ob8D)
                                                    and ball.colliderect(Ob8L)
                                                )
                                                or (
                                                    ball.colliderect(Ob8D)
                                                    and ball.colliderect(Ob8R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob9):
                                            if ball.colliderect(Ob9L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob9L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob9U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob9D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob9U)
                                                    and ball.colliderect(Ob9L)
                                                )
                                                or (
                                                    ball.colliderect(Ob9U)
                                                    and ball.colliderect(Ob9R)
                                                )
                                                or (
                                                    ball.colliderect(Ob9D)
                                                    and ball.colliderect(Ob9L)
                                                )
                                                or (
                                                    ball.colliderect(Ob9D)
                                                    and ball.colliderect(Ob9R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob10):
                                            if ball.colliderect(Ob10L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob10L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob10U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob10D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = D(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob10U)
                                                    and ball.colliderect(Ob10L)
                                                )
                                                or (
                                                    ball.colliderect(Ob10U)
                                                    and ball.colliderect(Ob10R)
                                                )
                                                or (
                                                    ball.colliderect(Ob10D)
                                                    and ball.colliderect(Ob10L)
                                                )
                                                or (
                                                    ball.colliderect(Ob10D)
                                                    and ball.colliderect(Ob10R)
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

                                            uy += ay
                                            ux -= ax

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
                                        else:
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
                                            print(Strokes)
                                            BALL_FALL_SOUND.play()
                                            sql = (
                                                "select Strokes from data where Name ="
                                                " '{}'".format(user_text.strip())
                                            )
                                            sql1="update data set Hole=game"
                                            cursor.execute(sql)
                                            high_score = cursor.fetchall()
                                            if high_score[0][0] <= Strokes:
                                                sql = (
                                                    "update data set Current_Strokes ="
                                                    " {},Hole = 'DONE' where Name ="
                                                    " '{}'".format(
                                                        Strokes, user_text.strip()
                                                    )
                                                )
                                                cursor.execute(sql)
                                                obj.commit()
                                            else:
                                                sql = (
                                                    "update data set Current_Strokes ="
                                                    " {},Hole = 'DONE', Strokes = {}"
                                                    " where Name = '{}'".format(
                                                        Strokes,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                )
                                                cursor.execute(sql)
                                                obj.commit()
                                            balls.clear()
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
                                            if ball.colliderect(Ob7L):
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

                                        if ball.colliderect(Ob8):
                                            if ball.colliderect(Ob8L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob8L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob8U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob8D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob8U)
                                                    and ball.colliderect(Ob8L)
                                                )
                                                or (
                                                    ball.colliderect(Ob8U)
                                                    and ball.colliderect(Ob8R)
                                                )
                                                or (
                                                    ball.colliderect(Ob8D)
                                                    and ball.colliderect(Ob8L)
                                                )
                                                or (
                                                    ball.colliderect(Ob8D)
                                                    and ball.colliderect(Ob8R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob9):
                                            if ball.colliderect(Ob9L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob9L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob9U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob9D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob9U)
                                                    and ball.colliderect(Ob9L)
                                                )
                                                or (
                                                    ball.colliderect(Ob9U)
                                                    and ball.colliderect(Ob9R)
                                                )
                                                or (
                                                    ball.colliderect(Ob9D)
                                                    and ball.colliderect(Ob9L)
                                                )
                                                or (
                                                    ball.colliderect(Ob9D)
                                                    and ball.colliderect(Ob9R)
                                                )
                                            ):
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                        if ball.colliderect(Ob10):
                                            if ball.colliderect(Ob10L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob10L):
                                                ux = -ux
                                                ax = -ax
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                ux += ax
                                                uy -= ay
                                            if ball.colliderect(Ob10U):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if ball.colliderect(Ob10D):
                                                uy = -uy
                                                ay = -ay
                                                ball, ux, uy, ax, ay = A(
                                                    ux, uy, ax, ay, case
                                                )

                                                uy += ay
                                                ux -= ax
                                            if (
                                                (
                                                    ball.colliderect(Ob10U)
                                                    and ball.colliderect(Ob10L)
                                                )
                                                or (
                                                    ball.colliderect(Ob10U)
                                                    and ball.colliderect(Ob10R)
                                                )
                                                or (
                                                    ball.colliderect(Ob10D)
                                                    and ball.colliderect(Ob10L)
                                                )
                                                or (
                                                    ball.colliderect(Ob10D)
                                                    and ball.colliderect(Ob10R)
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

                                            uy += ay
                                            ux -= ax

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

                                        plot(
                                            screen3,
                                            Strokes,
                                            lineplot=False,
                                            h=endph,
                                            k=endpk,
                                            colour="W",
                                        )

                                        if ball.colliderect(hole):
                                            print(Strokes)

                                            BALL_FALL_SOUND.play()
                                            sql = (
                                                "select Strokes from data where Name ="
                                                " '{}'".format(user_text.strip())
                                            )
                                            cursor.execute(sql)
                                            high_score = cursor.fetchall()
                                            if high_score[0][0] <= Strokes:
                                                sql = (
                                                    "update data set Current_Strokes ="
                                                    " {},Hole = 'DONE' where Name ="
                                                    " '{}'".format(
                                                        Strokes, user_text.strip()
                                                    )
                                                )
                                                cursor.execute(sql)
                                                obj.commit()
                                            else:
                                                sql = (
                                                    "update data set Current_Strokes ="
                                                    " {},Hole = 'DONE', Strokes = {}"
                                                    " where Name = '{}'".format(
                                                        Strokes,
                                                        Strokes,
                                                        user_text.strip(),
                                                    )
                                                )
                                                cursor.execute(sql)
                                                obj.commit()
                                            balls.clear()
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
            "Level :- Level 4.4", True, (255, 255, 255)
        )
        screen3.blit(level_displayer, (30, 0))

        if colour == "R":
            text3 = smallfont.render("X", True, (255, 0, 0))
            screen3.blit(text3, (1880, 0))
        if colour == "W":
            text3 = smallfont.render("X", True, (255, 255, 255))
            screen3.blit(text3, (1880, 0))

        # obstacles for hole 3
        global Ob1, Ob2, Ob3, Ob4, Ob5, Ob1U, Ob1D, Ob1L, Ob1R, Ob2U, Ob2D, Ob2L, Ob2R, Ob3U, Ob3D, Ob3L, Ob3R, Ob4U, Ob4D, Ob4L, Ob4R, Ob5U, Ob5D, Ob5L, Ob5R, Ob6, Ob6L, Ob6R, Ob6U, Ob6D, Ob7, Ob7L, Ob7U, Ob7R, Ob7D, Ob8, Ob8L, Ob8U, Ob8R, Ob8D, Ob9, Ob9L, Ob9U, Ob9R, Ob9D, Ob10, Ob10L, Ob10U, Ob10R, Ob10D
        Ob1 = pygame.draw.rect(screen3, (0, 0, 0), (640, 220, 640, 20))  # outer top
        Ob1U = pygame.Rect(640, 220, 640, 5)
        Ob1D = pygame.Rect(640, 240, 640, 5)
        Ob1L = pygame.Rect(640, 220, 20, 20)
        Ob1R = pygame.Rect(1280, 220, 20, 20)

        Ob2 = pygame.draw.rect(screen3, (0, 0, 0), (640, 840, 640, 20))  # outer bottom
        Ob2U = pygame.Rect(640, 840, 640, 5)
        Ob2D = pygame.Rect(640, 860, 640, 5)
        Ob2L = pygame.Rect(640, 840, 20, 20)
        Ob2R = pygame.Rect(1280, 840, 20, 20)

        Ob3 = pygame.draw.rect(screen3, (0, 0, 0), (640, 336, 20, 408))  # outer left
        Ob3U = pygame.Rect(640, 336, 20, 20)
        Ob3D = pygame.Rect(640, 744, 20, 20)
        Ob3L = pygame.Rect(640, 336, 5, 408)
        Ob3R = pygame.Rect(660, 336, 5, 408)

        Ob4 = pygame.draw.rect(screen3, (0, 0, 0), (1260, 336, 20, 408))  # outer right
        Ob4U = pygame.Rect(1260, 336, 20, 20)
        Ob4D = pygame.Rect(1260, 744, 20, 20)
        Ob4L = pygame.Rect(1260, 336, 5, 408)
        Ob4R = pygame.Rect(1280, 336, 5, 408)

        Ob5 = pygame.draw.rect(screen3, (0, 0, 0), (756, 356, 20, 368))  # inner left
        Ob5U = pygame.Rect(756, 356, 20, 20)
        Ob5D = pygame.Rect(756, 724, 20, 20)
        Ob5L = pygame.Rect(756, 356, 5, 368)
        Ob5R = pygame.Rect(776, 356, 5, 368)

        Ob6 = pygame.draw.rect(screen3, (0, 0, 0), (1164, 356, 20, 368))  # inner right
        Ob6U = pygame.Rect(1164, 356, 20, 20)
        Ob6D = pygame.Rect(1164, 724, 20, 20)
        Ob6L = pygame.Rect(1164, 356, 5, 368)
        Ob6R = pygame.Rect(1184, 356, 5, 368)

        Ob7 = pygame.draw.rect(
            screen3, (0, 0, 0), (756, 336, 162, 20)
        )  # inner top left
        Ob7U = pygame.Rect(756, 336, 162, 5)
        Ob7D = pygame.Rect(756, 356, 162, 5)
        Ob7L = pygame.Rect(756, 336, 20, 20)
        Ob7R = pygame.Rect(918, 336, 20, 20)

        Ob8 = pygame.draw.rect(
            screen3, (0, 0, 0), (756, 724, 162, 20)
        )  # inner bottom left
        Ob8U = pygame.Rect(756, 724, 162, 5)
        Ob8D = pygame.Rect(756, 744, 162, 5)
        Ob8L = pygame.Rect(756, 724, 20, 20)
        Ob8R = pygame.Rect(918, 724, 20, 20)

        Ob9 = pygame.draw.rect(
            screen3, (0, 0, 0), (1026, 336, 158, 20)
        )  # inner top right
        Ob9U = pygame.Rect(1026, 336, 158, 5)
        Ob9D = pygame.Rect(1026, 356, 158, 5)
        Ob9L = pygame.Rect(1026, 336, 20, 20)
        Ob9R = pygame.Rect(1184, 336, 20, 20)

        Ob10 = pygame.draw.rect(
            screen3, (0, 0, 0), (1026, 724, 158, 20)
        )  # inner bottom right
        Ob10U = pygame.Rect(1026, 724, 158, 5)
        Ob10D = pygame.Rect(1026, 744, 158, 5)
        Ob10L = pygame.Rect(1026, 724, 20, 20)
        Ob10R = pygame.Rect(1184, 724, 20, 20)

        # screen2.blit(flag,(1740,570))

        global hole
        hole = pygame.draw.circle(screen3, (0, 0, 0), (960, 540), 20)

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
        t = random.choice(P)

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

                        if balls == []:
                            done = True
                            pygame.quit()
                            break

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                        done = True

                if event.type == pygame.QUIT:
                    done = True
            if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                plot(screen3, Strokes, lineplot=False, h=0, k=0, colour="R")
        pygame.quit()

    play()
