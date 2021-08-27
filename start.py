# imports
#from __levels__.hole4_4 import hole4_4
#from __levels__.hole4_3 import hole4_3
#from __levels__.hole4_2 import hole4_2
#from __levels__.hole4_1 import hole4_1
#from __levels__.hole3 import hole3
#from __levels__.hole2 import hole2
from __levels__.game import play
import pygame
import mysql.connector as m
from __levels__.setup import Ball
import os


path = str(os.getcwd().encode("UTF-8"))
path = path[path.find("Users") + 7 : :]
path = path[0 : path.find("\\") :]
if path == "sathy":
    pwd = "Sathyapramodh@1231123"
elif path == "Akash":
    pwd = "#1Ndr0med1_"
else:
    pwd = "root"


obj = m.connect(host = "localhost",user = "root",password = pwd,db = "Project")
if obj.is_connected():
    print("Connected")

obj = m.connect(host="localhost", user="root", password=pwd, db="Project")

cursor = obj.cursor()
sql1 = (
    "create table if not exists Data(Name varchar(50) PRIMARY KEY,Strokes integer,Hole"
    " varchar(30),R integer,G integer,B integer,Current_Strokes integer)"
)
cursor.execute(sql1)
obj.commit()

# initiating pygame and setting all the required variables to their defaults
pygame.init()
screen = pygame.display.set_mode()  # the opening screen
pygame.display.toggle_fullscreen()
capt = pygame.display.set_caption("MiniGolf!")

# declaring the font required for the opening screen
smallfont = pygame.font.SysFont("Corbel", 45)

# creating the text for the opening screen
text1 = smallfont.render("< Play >", True, (255, 255, 255))
text2 = smallfont.render("< Close >", True, (255, 255, 255))


def COLOUR_SELECT():
    # setting a blank tuple for the colour
    color = ()

    WIDTH, HEIGHT = (1920, 1080)

    screen_colour = pygame.display.set_mode((WIDTH, HEIGHT))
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

    R = ["WHITE", "GREY", "CYAN", "PINK", "PURPLE", "RED", "BLUE_DARK", "BLUE_LIGHT"]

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

    def COLOUR():
        nonlocal color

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
            global FONT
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

    COLOUR()

    return color


def leaderboard():
    global cursor, screen_login, smallfont
    sql = "select * from data order by Strokes"
    cursor.execute(sql)
    data = cursor.fetchall()
    k = 160
    for i in data:
        l = 70
        for j in i:
            elem = smallfont.render(str(j), True, (255, 255, 255))
            screen_login.blit(elem, (l, k))
            l += 800
        k += 50


def login():
    global screen_login, smallfont2, user_text
    screen_login = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    screen_login.fill((0, 175, 0))
    capt = pygame.display.set_caption("MiniGolf")
    done = False
    smallfont2 = pygame.font.SysFont("Corbel", 55)
    user_text = ""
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
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                if user_text.strip():
                    flag = 0
                    sql = "select Name from data"
                    cursor.execute(sql)
                    names = cursor.fetchall()
                    if (user_text.strip(),) in names:
                        flag = 1
                    if flag == 0:
                        message = smallfont2.render(
                            "Welcome " + user_text.strip() + "!", True, (255, 255, 255)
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
                                        "insert into data"
                                        " values('{}',0,game,{},{},{},0)".format(
                                            user_text.strip(), R, G, B
                                        )
                                    )
                                    cursor.execute(sql)
                                    obj.commit()
                                    play(obj, cursor, 0, user_text.strip())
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
                                        "select Hole,Current_Strokes from data where"
                                        " Name = '{}'".format(user_text.strip())
                                    )
                                    cursor.execute(sql)
                                    levels = cursor.fetchall()

                                    for i in levels:
                                        if i[0] == "game" or i[0] == "DONE":
                                            play(obj, cursor, 0, user_text.strip())
                                        elif i[0] == "hole2":
                                            hole2(obj, cursor, i[1], user_text.strip())
                                        elif i[0] == "hole3":
                                            hole3(obj, cursor, i[1], user_text.strip())
                                        elif i[0] == "hole4_1":
                                            hole4_1(
                                                obj, cursor, i[1], user_text.strip()
                                            )
                                        elif i[0] == "hole4_2":
                                            hole4_2(
                                                obj, cursor, i[1], user_text.strip()
                                            )
                                        elif i[0] == "hole4_3":
                                            hole4_3(
                                                obj, cursor, i[1], user_text.strip()
                                            )

                                        elif i[0] == "hole4_4":
                                            hole4_4(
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


# OPENING SCREEN
done = False

# declaring a while loop to check if the user has QUIT the program
while not done:

    # drawing the required objects on the OPENING SCREEN
    pygame.draw.rect(screen, (0, 175, 0), [0, 0, 1920, 1080])
    screen.blit(text1, (900, 530))  # <Play> button
    screen.blit(text2, (895, 590))  # <Close> button

    # initialising an event logger
    for event in pygame.event.get():

        # getting the position of the mouse for the buttons on the screen
        mouse = pygame.mouse.get_pos()

        # checking if the user has clicked on the button <Play>
        if 900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579:
            if event.type == pygame.MOUSEBUTTONDOWN:

                # closing the OPENING SCREEN and calling def play()
                done = True
                screen.fill((0, 175, 0))
                login()
                break

        # checking if the user has clicked on the button <Close>
        if 895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650:
            if event.type == pygame.MOUSEBUTTONDOWN:

                # closing the OPENING SCREEN
                done = True

        # closing the opening screen if the user clicks on the "X" button from the taskbar
        if event.type == pygame.QUIT:
            done = True

    # getting the position of the mouse
    mouse = pygame.mouse.get_pos()

    # checking if the user hovers the mouse over <Play> or <Close> and changing the colour of the button to Red
    if 900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579:
        text11 = smallfont.render("< Play >", True, (255, 0, 0))
        screen.blit(text11, (900, 530))

    if 895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650:
        text22 = smallfont.render("< Close >", True, (255, 0, 0))
        screen.blit(text22, (895, 590))

    # updating the display after each iteration
    pygame.display.flip()

pygame.quit()
obj.close()
