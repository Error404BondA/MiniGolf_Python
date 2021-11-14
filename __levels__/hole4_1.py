try:
    """
    This is Level 4.1 of MiniGolf.
    """
    import math
    import time
    import random
    import pygame
    from __levels__.setup import Ball
    from __levels__.hole4_2 import hole4_2
    from __levels__.hole4_3 import hole4_3
    from __levels__.hole4_4 import hole4_4
    from __levels__.physics import obstacle_create, obstacle_collide

    pygame.mixer.init()
    BALL_HIT_SOUND = pygame.mixer.Sound(r"Media/BALL_HIT_SOUNDS.wav")
    BALL_FALL_SOUND = pygame.mixer.Sound(r"Media/BALL_FALL_SOUNDS.wav")

    def hole4_1(obj1, cursor1, Strokes1, user_text1):
        """
        This is the function that is called from start.py,
        to play the level.
        """
        global obj, cursor, Strokes, user_text
        obj = obj1
        cursor = cursor1
        Strokes = Strokes1
        user_text = user_text1

        balls = []

        pygame.init()

        Strokes_font = pygame.font.SysFont("Corbel", 40)

        def hit(ux, uy, ax, ay, case):
            """
            This is a function that handles the cases,
            According to the direction of the ball set.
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
            return ball, ux, uy, ax, ay

        def game(screen2, balls):
            """
            This is a function for the game mechanics.
            """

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

            v = 2
            theta = v / 150
            cos = math.cos(theta)
            sin = math.sin(theta)
            ph = ball.x + 150
            pk = ball.y

            case = 0
            tanendtheta = 0

            while True:
                pygame.event.pump()
                key = pygame.key.get_pressed()
                if key[pygame.K_d]:
                    v = 2
                    ph -= v * sin
                    pk += v * cos
                    plot(screen2, Strokes, lineplot=True, h=ph, k=pk)

                    theta += v / 150

                    cos = math.cos(theta)
                    sin = math.sin(theta)

                elif not key[pygame.K_d]:
                    endph = ph
                    endpk = pk

                    plot(screen2, Strokes, lineplot=True, h=endph, k=endpk)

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
                    plot(screen2, Strokes, lineplot=True, h=ph, k=pk)

                    theta += v / 150

                    cos = math.cos(theta)
                    sin = math.sin(theta)

                elif not key[pygame.K_a]:
                    endph = ph
                    endpk = pk

                    plot(screen2, Strokes, lineplot=True, h=endph, k=endpk)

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

                        for event1 in pygame.event.get():
                            if (
                                event1.type == pygame.KEYDOWN
                                and event1.key == pygame.K_w
                            ):
                                Strokes += 1
                                flag = 1
                                t2 = time.time()
                                T = t2 - t1
                                u, a = Ball.move(T)

                                sinendtheta = (tanendtheta) / (
                                    1 + (tanendtheta) ** 2
                                ) ** (1 / 2)
                                cosendtheta = (1) / (1 + (tanendtheta) ** 2) ** (1 / 2)

                                uy = u * (sinendtheta)
                                ux = u * (cosendtheta)
                                ax = a * cosendtheta
                                ay = a * sinendtheta

                                while u > 0:

                                    Ob_boolean = obstacle_collide(
                                        ob=Ob_bounds, ball=ball
                                    )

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

                                    plot(
                                        screen2,
                                        Strokes,
                                        lineplot=False,
                                        h=endph,
                                        k=endpk,
                                    )

                                    for ia in L_H:
                                        if ball.colliderect(ia):
                                            BALL_FALL_SOUND.play()

                                            j = random.choice(L_S)
                                            if j == "hole4_2":

                                                pygame.quit()
                                                sql = (
                                                    "update Data set"
                                                    " Current_Strokes = {}, Hole ="
                                                    " 'hole4_2' where Name = '{}'".format(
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
                                                    "update Data set"
                                                    " Current_Strokes = {}, Hole ="
                                                    " 'hole4_3' where Name = '{}'".format(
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
                                                    "update Data set"
                                                    " Current_Strokes = {}, Hole ="
                                                    " 'hole4_4' where Name = '{}'".format(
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
                            if event1.type == pygame.QUIT:
                                done = True

                        i = i + t
                        if flag == 1:
                            break
                    break

        def plot(screen3, Strokes, lineplot, h, k):
            """
            This is a function that plots the necessary objects.
            """

            pygame.draw.rect(screen3, (0, 175, 0), [0, 0, 1920, 1080])

            global left, lower, upper, right
            left = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 10, 1030])  # Left

            lower = pygame.draw.rect(screen3, (0, 0, 0), [30, 1050, 1870, 10])  # lower

            upper = pygame.draw.rect(screen3, (0, 0, 0), [30, 30, 1860, 10])  # Upper

            right = pygame.draw.rect(screen3, (0, 0, 0), [1890, 30, 10, 1020])  # Right

            stroke_text = Strokes_font.render(
                "Strokes : " + str(Strokes), True, (255, 255, 255)
            )
            screen3.blit(stroke_text, (880, 0))

            level_displayer = Strokes_font.render(
                "Level :- Level 4.1", True, (255, 255, 255)
            )
            screen3.blit(level_displayer, (30, 0))

            # obstacles for hole 3
            global Ob1, Ob2, Ob3, Ob4, Ob5, Ob6, Ob7

            Ob1 = pygame.draw.rect(screen3, (0, 0, 0), (640, 150, 290, 20))  # leftmost

            Ob2 = pygame.draw.rect(
                screen3, (0, 0, 0), (940, 220, 20, 140)
            )  # 2nd from left

            Ob3 = pygame.draw.rect(
                screen3, (0, 0, 0), (640, 410, 290, 20)
            )  # 2nd from right

            Ob4 = pygame.draw.rect(screen3, (0, 0, 0), (940, 480, 20, 140))  # Rightmost

            Ob5 = pygame.draw.rect(screen3, (0, 0, 0), (640, 670, 290, 20))  # Rightmost

            Ob6 = pygame.draw.rect(screen3, (0, 0, 0), (940, 740, 20, 140))  # Rightmost

            Ob7 = pygame.draw.rect(screen3, (0, 0, 0), (640, 930, 290, 20))  # Rightmost

            global Ob_bounds
            Ob_bounds = obstacle_create(Ob1, Ob2, Ob3, Ob4, Ob5, Ob6, Ob7)

            pygame.draw.circle(screen3, tup, (ball.x, ball.y), Ball.radius())

            global hole1, hole2, hole3
            hole1 = pygame.draw.circle(screen3, (0, 0, 0), (1540, 360), 20)

            hole2 = pygame.draw.circle(screen3, (0, 0, 0), (1630, 540), 20)

            hole3 = pygame.draw.circle(screen3, (0, 0, 0), (1540, 720), 20)

            if (lineplot == True) and len(balls) == 1:
                pygame.draw.line(screen3, (255, 255, 255), (ball.x, ball.y), (h, k))

            pygame.display.update()

        def play():
            """
            This is a function that initialises the screen,
            to start the game.
            """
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

                        plot(screen3, Strokes, lineplot=False, h=ab, k=ball.y)

                        if (
                            event.type == pygame.KEYDOWN
                            and event.key == pygame.K_RETURN
                        ):
                            count1 += 1
                    else:
                        if count3 == 0:

                            ab = ball.x + 150
                            plot(screen3, Strokes, lineplot=True, h=ab, k=ball.y)
                            count3 += 1

                            game(screen3, balls)

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                            done = True

                    if event.type == pygame.QUIT:
                        done = True
                if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                    plot(screen3, Strokes, lineplot=False, h=0, k=0)
            pygame.quit()

        play()


except:
    print("Done with execution")
