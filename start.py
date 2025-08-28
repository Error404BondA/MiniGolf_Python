"""
This is the module for the starting screen of MiniGolf.

Pre-requisites:
    - python (3.x is preferred)
    - pygame (the version that comes with pip install)
    - mysql-connector-python (installation instructions given below)
    - a running mysql database with the name "Project"

    For installation instructions of all these above listed modules,
    refer your OS's documentation.(Or just google :D).

Running the game:
    After ensuring that all the pre-requisites are met,
    open a terminal/command prompt and execute:
        $ cd <absolute path to MiniGolf folder>
        If you are using python3.x:
           $ python3 start.py
        If you are using python2.x:
           $ python start.py

    A fresh pygame screen should open up and you are all ready to go :).

To get the documentation for any definition type help(<Definition>) in REPL mode
(or interactive mode) after importing the necassary module.

Dependencies imported here:
    sys
    os
    mysql.connector
    pygame
    levels.level4_4
    levels.level4_3
    levels.level4_2
    levels.level4_1
    levels.level3
    levels.level2
    levels.level1
"""
# imports
try:
    import sys
    import os
    from mysql import connector as m
    import pygame
    from levels.level4_4 import level4_4_play
    from levels.level4_3 import level4_3_play
    from levels.level4_2 import level4_2_play
    from levels.level4_1 import level4_1_play
    from levels.level3 import level3_play
    from levels.level2 import level2_play
    from levels.level1 import level1_play
except ModuleNotFoundError:
    print("\nCouldn't import one or more of the necessary modules...\nCheck to see if you have them installed or check if your working directory is at 'MiniGolf/'\nError class raised: ModuleNotFoundError")
    sys.exit(1)
else:
    try:
# Connecting to the mysqldb and creating a new table
        path = os.getcwd()
        path = path[path.find("Users") + 7 : :]
        path = path[0 : path.find("\\") :]
        if path == "Akash":
            user = "root"
            PWD = "#1Ndr0med1_"
        elif path == "anbal":
            user = "root"
            PWD = "Strong_pass161"
        else:
            user = "pramodhsathya"
            PWD = "Sathyapramodh@1231123"

        try:
            obj = m.connect(host="localhost", user=user, password=PWD, db="Project")

            cursor = obj.cursor()
            sql1 = (
                "create table if not exists Data(Name varchar(50) PRIMARY KEY,Strokes integer,Hole"
                " varchar(30),R integer,G integer,B integer,Current_Strokes integer)"
            )
            cursor.execute(sql1)
            obj.commit()
        except m.errors.InterfaceError as e:
            print(
                "\nConnection to the mysql server could not be established.....\nTry checking if the mysql database server is on.\nError Code {}".format(e)
            )
            sys.exit(1)

# pygame initializations
        pygame.init()
        screen = pygame.display.set_mode()
        pygame.display.toggle_fullscreen()
        pygame.display.set_caption("MiniGolf!")

        smallfont = pygame.font.SysFont("Corbel", 45)

        text1 = smallfont.render("< Play >", True, (255, 255, 255))
        text2 = smallfont.render("< Close >", True, (255, 255, 255))


        def instructions():
            """
            Displays the instructions to use MiniGolf.
            Returns None.
            """
            # Initializations
            screen = pygame.display.set_mode()
            pygame.display.toggle_fullscreen()

            screen.fill((0, 170, 0))
            HEADING_FONT = pygame.font.SysFont("Corbel", 60)
            INSTR_FONT = pygame.font.SysFont("Corbel", 40)
            HEADING_LINE = HEADING_FONT.render("Instructions : ", True, (255, 255, 255))
            SUB_HEADING_1 = HEADING_FONT.render("How to Hit the ball : ", True, (255, 255, 255))
            HEADING1_LINE1 = INSTR_FONT.render(
                "1. Press Enter to draw the line to set the direction of the ball.",
                True,
                (255, 255, 255),
            )
            HEADING1_LINE2 = INSTR_FONT.render(
                "2. Press 'A' or 'D' to set the direction of the ball.",
                True,
                (255, 255, 255),
            )
            HEADING1_LINE3 = INSTR_FONT.render(
                "3. Press Spacebar when you are done with setting the direction, to set the power.",
                True,
                (255, 255, 255),
            )
            HEADING1_LINE4 = INSTR_FONT.render(
                "4. Press 'W' when you want to hit the ball.",
                True,
                (255, 255, 255),
            )
            SUB_HEADING_2 = HEADING_FONT.render(
                "General Instructions : ",
                True,
                (255, 255, 255),
            )
            HEADING2_LINE1 = INSTR_FONT.render(
                "1. Some Levels have Mystery Boxes in them.",
                True,
                (255, 255, 255),
            )
            HEADING2_LINE2 = INSTR_FONT.render(
                "If you are lucky, you might get boosted by the Mystery Box or you might get completely stopped by it. It is random!",
                True,
                (255, 255, 255),
            )
            HEADING2_LINE3 = INSTR_FONT.render(
                "2. The Enter key will take you to the next screen in the non-game screens and the Escape key will quit the game in any screen.",
                True,
                (255, 255, 255),
            )
            HEADING2_LINE4 = INSTR_FONT.render(
                "3. If you quit on any of the Levels your progress will get saved.",
                True,
                (255, 255, 255),
            )
            # Dynamic Rendering
            done = False
            while not done:
                heading_width = HEADING_LINE.get_width()
                screen.blit(HEADING_LINE, (960 - heading_width // 2, 0))
                screen.blit(SUB_HEADING_1, (20, 120))
                screen.blit(HEADING1_LINE1, (20, 180))
                screen.blit(HEADING1_LINE2, (20, 240))
                screen.blit(HEADING1_LINE3, (20, 300))
                screen.blit(HEADING1_LINE4, (20, 360))
                screen.blit(SUB_HEADING_2, (20, 480))
                screen.blit(HEADING2_LINE1, (20, 540))
                screen.blit(HEADING2_LINE2, (50, 600))
                screen.blit(HEADING2_LINE3, (20, 660))
                screen.blit(HEADING2_LINE4, (20, 720))

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        done = True
                        pygame.quit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            done = True
                            pygame.quit()
                        if event.key == pygame.K_RETURN:
                            login()
                            pygame.quit()

                pygame.display.update()


        def COLOUR_SELECT():
            """
            Manages and displays a list of colours for the user to select from.
            This selected colour is stored in the database and can never be changed.
            Returns a tuple.
            """
            # Initializations
            color = ()

            screen_colour = pygame.display.set_mode()
            pygame.display.toggle_fullscreen()
            screen_colour.fill((0, 175, 0))
            BLACK = (0, 0, 0)
            GREY = (128, 128, 128)

            WHITE = (255, 255, 255)
            RED = (255, 0, 0)
            BLUE_DARK = (0, 0, 255)
            BLUE_LIGHT = (0, 125, 255)
            PURPLE = (200, 0, 255)
            PINK = (255, 70, 150)
            CYAN = (0, 230, 230)

            global FONT
            FONT = pygame.font.SysFont("Corbel", 55)
            FONT1 = FONT.render("PICK YOUR COLOUR PLEASE", True, (255, 255, 255))
            screen.blit(FONT1, (800, 40))

            L = [WHITE, GREY, CYAN, PINK, PURPLE, RED, BLUE_DARK, BLUE_LIGHT]

            R = [
                "WHITE",
                "GREY",
                "CYAN",
                "PINK",
                "PURPLE",
                "RED",
                "BLUE_DARK",
                "BLUE_LIGHT",
            ]

            # Dynamic Rendering.
            for i in range(len(L)):

                x = 640
                Y = [175, 300, 415, 520, 645, 770, 895, 1020]

                if i == 1:

                    FONT = pygame.font.SysFont("Corbel", 55)
                    FONT1 = FONT.render((R[i]), True, (0, 0, 1))
                    screen.blit(FONT1, (x, Y[i]))

                if i == len(L) - 1:
                    FONT = pygame.font.SysFont("Corbel", 55)
                    FONT1 = FONT.render((R[i]), True, (0, 125, 150))
                    screen.blit(FONT1, (x, Y[i]))

                else:
                    FONT = pygame.font.SysFont("Corbel", 55)
                    FONT1 = FONT.render((R[i]), True, (L[i]))
                    screen.blit(FONT1, (x, Y[i]))

            pygame.display.update()

            x = 1280
            pygame.draw.circle(screen_colour, (WHITE), (x, 175), 20)

            pygame.draw.circle(screen_colour, (GREY), (x, 300), 20)

            pygame.draw.circle(screen_colour, (CYAN), (x, 415), 20)

            pygame.draw.circle(screen_colour, (PINK), (x, 520), 20)

            pygame.draw.circle(screen_colour, (PURPLE), (x, 645), 20)

            pygame.draw.circle(screen_colour, (RED), (x, 770), 20)

            pygame.draw.circle(screen_colour, (BLUE_DARK), (x, 895), 20)

            pygame.draw.circle(screen_colour, (BLUE_LIGHT), (x, 1020), 20)

            pygame.display.update()

            done = False
            while not done:

                FONT1 = FONT.render("PICK YOUR COLOUR PLEASE", True, (255, 255, 255))
                screen.blit(FONT1, (800, 40))
                for event in pygame.event.get():
                    mouse1 = pygame.mouse.get_pos()
                    if mouse1[0] > 621 and mouse1[0] < 812:
                        if mouse1[1] > 169 and mouse1[1] < 237:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = WHITE
                                done = True

                    if mouse1[0] > 624 and mouse1[0] < 782:
                        if mouse1[1] > 293 and mouse1[1] < 348:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = GREY
                                done = True

                    if mouse1[0] > 622 and mouse1[0] < 783:
                        if mouse1[1] > 407 and mouse1[1] < 470:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = CYAN
                                done = True

                    if mouse1[0] > 626 and mouse1[0] < 761:
                        if mouse1[1] > 512 and mouse1[1] < 573:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = PINK
                                done = True

                    if mouse1[0] > 626 and mouse1[0] < 833:
                        if mouse1[1] > 635 and mouse1[1] < 695:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = PURPLE
                                done = True

                    if mouse1[0] > 627 and mouse1[0] < 747:
                        if mouse1[1] > 764 and mouse1[1] < 818:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = RED
                                done = True

                    if mouse1[0] > 630 and mouse1[0] < 935:
                        if mouse1[1] > 889 and mouse1[1] < 957:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = BLUE_DARK
                                done = True

                    if mouse1[0] > 628 and mouse1[0] < 942:
                        if mouse1[1] > 1008 and mouse1[1] < 1073:
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                color = BLUE_LIGHT
                                done = True

                    if event.type == pygame.QUIT:
                        done = True
                pygame.display.update()

                for i in range(len(L)):

                    x = 640
                    Y = [175, 300, 415, 520, 645, 770, 895, 1020]

                    if i == 1:

                        FONT = pygame.font.SysFont("Corbel", 55)
                        FONT1 = FONT.render((R[i]), True, (0, 0, 1))
                        screen.blit(FONT1, (x, Y[i]))

                    if i == len(L) - 1:
                        FONT = pygame.font.SysFont("Corbel", 55)
                        FONT1 = FONT.render((R[i]), True, (0, 125, 150))
                        screen.blit(FONT1, (x, Y[i]))

                        FONT = pygame.font.SysFont("Corbel", 55)
                        FONT1 = FONT.render((R[i]), True, (L[i]))
                        screen.blit(FONT1, (x, Y[i]))
                    else:
                        FONT = pygame.font.SysFont("Corbel", 55)
                        FONT1 = FONT.render((R[i]), True, (L[i]))
                        screen.blit(FONT1, (x, Y[i]))

                mouse = pygame.mouse.get_pos()
                if mouse[0] > 621 and mouse[0] < 812:
                    if mouse[1] > 169 and mouse[1] < 237:
                        FONT1 = FONT.render("WHITE", True, BLACK)
                        screen.blit(FONT1, (640, 175))

                if mouse[0] > 624 and mouse[0] < 782:
                    if mouse[1] > 293 and mouse[1] < 348:
                        FONT1 = FONT.render("GREY", True, BLACK)
                        screen.blit(FONT1, (640, 300))

                if mouse[0] > 622 and mouse[0] < 783:
                    if mouse[1] > 407 and mouse[1] < 470:
                        FONT1 = FONT.render("CYAN", True, BLACK)
                        screen.blit(FONT1, (640, 415))

                if mouse[0] > 626 and mouse[0] < 761:
                    if mouse[1] > 512 and mouse[1] < 573:
                        FONT1 = FONT.render("PINK", True, BLACK)
                        screen.blit(FONT1, (640, 520))

                if mouse[0] > 626 and mouse[0] < 833:
                    if mouse[1] > 635 and mouse[1] < 695:
                        FONT1 = FONT.render("PURPLE", True, BLACK)
                        screen.blit(FONT1, (640, 645))

                if mouse[0] > 627 and mouse[0] < 747:
                    if mouse[1] > 764 and mouse[1] < 818:
                        FONT1 = FONT.render("RED", True, BLACK)
                        screen.blit(FONT1, (640, 770))

                if mouse[0] > 630 and mouse[0] < 935:
                    if mouse[1] > 889 and mouse[1] < 957:
                        FONT1 = FONT.render("BLUE_DARK", True, BLACK)
                        screen.blit(FONT1, (640, 895))

                if mouse[0] > 628 and mouse[0] < 942:
                    if mouse[1] > 1008 and mouse[1] < 1073:
                        FONT1 = FONT.render("BLUE_LIGHT", True, BLACK)
                        screen.blit(FONT1, (640, 1020))

                pygame.display.update()

            return color


        def leaderboard():
            """
            Displays the leaderboard.
            Displayed only for users who have played the game atleast once.
            Returns None.
            """
            # Initializations.
            global cursor, screen_login, smallfont
            sql = "select * from Data order by Strokes"
            HEADER1 = smallfont.render("Name", True, (255, 255, 255))
            HEADER2 = smallfont.render("High Score", True, (255, 255, 255))
            HEADER3 = smallfont.render("Saved Level", True, (255, 255, 255))
            screen_login.blit(HEADER1, (70, 160))
            screen_login.blit(HEADER2, (870, 160))
            screen_login.blit(HEADER3, (1670, 160))
            cursor.execute(sql)
            data = cursor.fetchall()
            list_of_zeros = []
            horizontal_count = 210

            # Dynamic Rendering.
            for row in data:
                vertical_count = 70
                if row[1] == 0:
                    list_of_zeros.append(row)
                    continue
                for value in row:
                    elem = smallfont.render(str(value), True, (255, 255, 255))
                    screen_login.blit(elem, (vertical_count, horizontal_count))
                    vertical_count += 800
                horizontal_count += 50
            for row in list_of_zeros:
                vertical_count = 70
                for value in row:
                    elem = smallfont.render(str(value), True, (255, 255, 255))
                    screen_login.blit(elem, (vertical_count, horizontal_count))
                    vertical_count += 800
                horizontal_count += 50


        def login():
            """
            Displays the login screen.
            Returns None.
            """
            # Initializations.
            global screen_login, smallfont2, user_text
            screen_login = pygame.display.set_mode()
            pygame.display.toggle_fullscreen()
            screen_login.fill((0, 175, 0))
            pygame.display.set_caption("MiniGolf")
            done = False
            smallfont2 = pygame.font.SysFont("Corbel", 55)
            user_text = ""
            # Dynamic Rendering.
            while not done:
                mouse = pygame.mouse.get_pos()
                if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                    cross = smallfont2.render("X", True, (255, 0, 0))
                else:
                    cross = smallfont2.render("X", True, (255, 255, 255))
                surface = smallfont2.render(user_text.strip(), True, (255, 255, 255))
                init_display = smallfont2.render(
                    "Please Enter your Name :-", True, (255, 255, 255)
                )
                screen_login.blit(init_display, (1920 // 2 - 230, 1080 // 2 - 90))
                screen_login.blit(surface, (1920 // 2 - 100, 1080 // 2 - 30))
                screen_login.blit(cross, (1880, 0))

                for event in pygame.event.get():
                    mouse = pygame.mouse.get_pos()
                    if event.type == pygame.QUIT:
                        done = True
                    if event.type == pygame.KEYDOWN:
                        user_text += event.unicode
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
                        user_text2 = ""
                        for i in range(len(user_text) - 2):
                            user_text2 += user_text[i]
                        user_text = user_text.replace(user_text, user_text2)
                        screen_login.fill((0, 175, 0))
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                        done = True

                    # Filtering using data provided by the sql database.
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                        if user_text.strip():
                            flag = 0
                            sql = "select Name from Data"
                            cursor.execute(sql)
                            names = cursor.fetchall()
                            if (user_text.strip(),) in names:
                                flag = 1
                            if flag == 0:
                                message = smallfont2.render(
                                    "Welcome " + user_text.strip() + "!",
                                    True,
                                    (255, 255, 255),
                                )
                                screen_login.fill((0, 175, 0))
                                screen_login.blit(message, (1920 // 2 - 200, 40))

                                done1 = False
                                while not done1:
                                    screen_login.blit(message, (1920 // 2 - 200, 40))
                                    for event2 in pygame.event.get():
                                        if (
                                            event2.type == pygame.KEYDOWN
                                            and event2.key == pygame.K_RETURN
                                        ):
                                            done = True
                                            done1 = True
                                            R, G, B = COLOUR_SELECT()
                                            sql = (
                                                "insert into Data"
                                                " values('{}',0,'game',{},{},{},0)".format(
                                                    user_text.strip(), R, G, B
                                                )
                                            )
                                            cursor.execute(sql)
                                            obj.commit()
                                            level1_play(obj, cursor, 0, user_text.strip())
                                            sys.exit()
                                        if event2.type == pygame.QUIT:
                                            done = True
                                            done1 = True
                                    pygame.display.update()

                            else:
                                message = smallfont2.render(
                                    "Welcome Back " + user_text.strip() + "!",
                                    True,
                                    (255, 255, 255),
                                )
                                message1 = smallfont2.render(
                                    "Current Leaderboard :-", True, (255, 255, 255)
                                )
                                screen_login.fill((0, 175, 0))
                                screen_login.blit(message, (1920 // 2 - 300, 40))
                                done1 = False
                                while not done1:
                                    screen_login.blit(message, (1920 // 2 - 300, 40))
                                    screen_login.blit(message1, (1920 // 2 - 300, 100))
                                    leaderboard()
                                    for event2 in pygame.event.get():
                                        if (
                                            event2.type == pygame.KEYDOWN
                                            and event2.key == pygame.K_RETURN
                                        ):
                                            done = True
                                            done1 = True
                                            sql = (
                                                "select Hole,Current_Strokes from Data where"
                                                " Name = '{}'".format(user_text.strip())
                                            )
                                            cursor.execute(sql)
                                            levels = cursor.fetchall()
                                            # Filtering based on the data from the database.
                                            for i in levels:
                                                if i[0] == "game" or i[0] == "DONE":
                                                    level1_play(
                                                        obj, cursor, 0, user_text.strip()
                                                    )
                                                elif i[0] == "hole2":
                                                    level2_play(
                                                        obj, cursor, i[1], user_text.strip()
                                                    )
                                                elif i[0] == "hole3":
                                                    level3_play(
                                                        obj, cursor, i[1], user_text.strip()
                                                    )
                                                elif i[0] == "hole4_1":
                                                    level4_1_play(
                                                        obj, cursor, i[1], user_text.strip()
                                                    )
                                                elif i[0] == "hole4_2":
                                                    level4_2_play(
                                                        obj, cursor, i[1], user_text.strip()
                                                    )
                                                elif i[0] == "hole4_3":
                                                    level4_3_play(
                                                        obj, cursor, i[1], user_text.strip()
                                                    )

                                                elif i[0] == "hole4_4":
                                                    level4_4_play(
                                                        obj, cursor, i[1], user_text.strip()
                                                    )

                                        if event2.type == pygame.QUIT:
                                            done = True
                                            done1 = True
                                    pygame.display.update()
                        else:
                            continue

                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if 1880 <= mouse[0] <= 1920 and 0 <= mouse[1] <= 40:
                            done = True

                pygame.display.update()
            else:
                pygame.quit()
                sys.exit()


        def main():
            """
            Loads the pygame screen and proceeds with the execution of the game.
            Returns None.
            """
            # Initializations.
            done = False

            while not done:

                pygame.draw.rect(screen, (0, 175, 0), [0, 0, 1920, 1080])
                screen.blit(text1, (900, 530))
                screen.blit(text2, (895, 590))
                for event in pygame.event.get():

                    mouse = pygame.mouse.get_pos()

                    if 900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579:
                        if event.type == pygame.MOUSEBUTTONDOWN:

                            done = True
                            screen.fill((0, 175, 0))
                            instructions()
                            break

                    if 895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650:
                        if event.type == pygame.MOUSEBUTTONDOWN:

                            done = True

                    if event.type == pygame.QUIT:
                        done = True

                mouse = pygame.mouse.get_pos()

                if 900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579:
                    text11 = smallfont.render("< Play >", True, (255, 0, 0))
                    screen.blit(text11, (900, 530))

                if 895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650:
                    text22 = smallfont.render("< Close >", True, (255, 0, 0))
                    screen.blit(text22, (895, 590))

                pygame.display.flip()

            pygame.quit()
            obj.close()

        if __name__ == "__main__":
            main()
    except pygame.error:
        print("\nExecution done....Exiting!")
        sys.exit()
