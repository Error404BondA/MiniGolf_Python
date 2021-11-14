try:
    """
    This is Level 3 of MiniGolf.
    """
    import math
    import time
    import pygame
    from __levels__.setup import Ball
    from __levels__.hole4_1 import hole4_1
    from __levels__.physics import obstacle_create, obstacle_collide

    pygame.mixer.init()
    BALL_HIT_SOUND = pygame.mixer.Sound(r"Media/BALL_HIT_SOUNDS.wav")
    BALL_FALL_SOUND = pygame.mixer.Sound(r"Media/BALL_FALL_SOUNDS.wav")

    def hole3(obj1, cursor1, Strokes1, user_text1):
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

        def transition():
            """
            This is a function that displays the transition screen.
            """
            pygame.init()
            screen4 = pygame.display.set_mode()
            pygame.display.toggle_fullscreen()
            capt = pygame.display.set_caption("MiniGolf!")
            smallfont2 = pygame.font.SysFont("Corbel", 70)
            text31 = smallfont2.render("Level 3 Complete!", True, (255, 255, 255))
            text32 = smallfont2.render(
                "Strokes = " + str(Strokes), True, (255, 255, 255)
            )
            text33 = smallfont2.render(
                "Click anywhere to Continue!", True, (255, 255, 255)
            )

            done = False
            while not done:
                for event in pygame.event.get():
                    screen4.fill((0, 175, 0))
                    screen4.blit(text31, (710, 270))
                    screen4.blit(text32, (800, 450))
                    screen4.blit(text33, (630, 600))
                    if event.type == pygame.QUIT:
                        done = True
                pygame.display.flip()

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

            global Strokes, ball, condition

            v = 2
            theta = v / 150
            cos = math.cos(theta)
            sin = math.sin(theta)
            ph = ball.x + 150
            pk = ball.y
            count2 = 0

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

                                    if ball.colliderect(hole):
                                        BALL_FALL_SOUND.play()

                                        sql = (
                                            "update Data set Current_Strokes = {},"
                                            " Hole = 'hole4_1' where Name = '{}'".format(
                                                Strokes, user_text.strip()
                                            )
                                        )
                                        cursor.execute(sql)
                                        obj.commit()
                                        hole4_1(obj, cursor, Strokes, user_text.strip())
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

                                    plot(
                                        screen2,
                                        Strokes,
                                        lineplot=False,
                                        h=endph,
                                        k=endpk,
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
                                            )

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
            This is a function that plots the objects.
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
                "Level :- Level 3", True, (255, 255, 255)
            )
            screen3.blit(level_displayer, (30, 0))

            # obstacles for hole 3
            global Ob1, Ob2, Ob3, Ob4, Ob5, mybox
            Ob1 = pygame.draw.rect(
                screen3, (0, 0, 0), (340, 240, 1240, 600)
            )  # big rectangle

            Ob2 = pygame.draw.rect(screen3, (0, 0, 0), (160, 510, 60, 60))  # left small

            Ob3 = pygame.draw.rect(
                screen3, (0, 0, 0), (1700, 510, 60, 60)
            )  # right small

            Ob4 = pygame.draw.rect(
                screen3, (0, 0, 0), (810, 132.5, 300, 15)
            )  # upper big

            Ob5 = pygame.draw.rect(
                screen3, (0, 0, 0), (810, 932.5, 300, 15)
            )  # lower big

            global Ob_bounds
            Ob_bounds = obstacle_create(Ob1, Ob2, Ob3, Ob4, Ob5)

            global hole
            hole = pygame.draw.circle(screen3, (0, 0, 0), (1780, 990), 20)

            pygame.draw.circle(screen3, tup, (ball.x, ball.y), Ball.radius())

            if (lineplot == True) and len(balls) == 1:
                pygame.draw.line(screen3, (255, 255, 255), (ball.x, ball.y), (h, k))

            if condition == True:
                mybox = pygame.draw.rect(screen3, (0, 200, 200), (680, 950, 90, 90))

            pygame.display.update()

        def play():
            """
            This is the function that initialises the screen,
            and starts the game.
            """
            global condition
            condition = True

            screen3 = pygame.display.set_mode()

            pygame.display.toggle_fullscreen()

            pygame.display.set_caption("MiniGolf!")

            done = False

            global ball, tup
            t = (140, 90)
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

                            if balls == []:
                                done = True
                                pygame.quit()
                                transition()
                                break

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
