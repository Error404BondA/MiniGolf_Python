try:
    """
    This is the setup module for MiniGolf.
    """
    import math
    import random
    import pygame

    class Ball:
        """
        This is a class that initialises the ball properties.
        """

        global L1, L2, L3, L4, L5, L6, user_text
        L1 = []
        L2 = []
        L3 = []
        L4 = []
        L5 = []
        L6 = []
        for i in range(0, 10 ** 4):
            k1 = 2 + (i - 1) * 6
            L1.append(k1)
            k2 = 1 + (i - 1) * 6
            L2.append(k2)
            k3 = 0 + (i - 1) * 6
            L3.append(k3)
            k4 = 3 + (i - 1) * 6
            L4.append(k4)
            k5 = 4 + (i - 1) * 6
            L5.append(k5)
            k6 = 5 + (i - 1) * 6
            L6.append(k6)

        def move(T, u=0, box=False):
            """
            This is a function that returns the initial velocity,
            and the deceleration of the ball.
            """
            if not box:
                T1 = math.floor(T)

                if T1 in L1 or T1 in L4:
                    u, a = 15, 0.2
                if T1 in L2 or T1 in L5:
                    u, a = 11, 0.2
                if T1 in L3 or T1 in L6:
                    u, a = 8, 0.2

            else:

                L = ["Very Fast", "Fast", "Slow", "Very Slow", "Stop"]
                l = random.choice(L)
                if l == L[0]:
                    u += 10
                    a = 0.2

                elif l == L[1]:
                    u += 7
                    a = 0.2

                elif l == L[2]:
                    u -= 3
                    a = 0.2

                elif l == L[3]:
                    u -= 5
                    a = 0.2

                else:
                    u -= u
                    a = 0.2

            return u, a

        def radius():
            """
            This is a function that returns the radius property of the ball.
            """
            r = 10
            return r

        def plot(screen, t, user_text, cursor):
            """
            This is the function that plots the ball and returns the object.
            """
            sql = "select R,G,B from Data where Name = '{}'".format(user_text.strip())
            cursor.execute(sql)
            ret = cursor.fetchall()[0]
            ball = pygame.draw.circle(screen, ret, t, Ball.radius())
            return ball, ret


except:
    print("Done with execution")
