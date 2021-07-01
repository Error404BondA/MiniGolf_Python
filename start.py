#imports
from __levels__.hole4_4 import hole4_4
from __levels__.hole4_3 import hole4_3
from __levels__.hole4_2 import hole4_2
from __levels__.hole4_1 import hole4_1
from __levels__.hole3 import hole3
from __levels__.hole2 import hole2
from __levels__.game import play
import pygame
import csv
#initiating pygame and setting all the required variables to their defaults
pygame.init()
screen = pygame.display.set_mode()  # the opening screen
pygame.display.toggle_fullscreen()
capt = pygame.display.set_caption("MiniGolf!")

#declaring the font required for the opening screen
smallfont = pygame.font.SysFont("Corbel", 45)

#creating the text for the opening screen
text1 = smallfont.render("< Play >", True, (255, 255, 255))
text2 = smallfont.render("< Close >", True, (255, 255, 255))

def leaderboard():
    file = open("Database\\Data.csv","r")
    reader = csv.reader(file)
    k = 160
    for row in reader:
        l = 0
        try:
            for i in row:
                msg = smallfont2.render(i.strip(),True,(255,255,255))
                screen_login.blit(msg,(l,k))
                pygame.display.update()
                l += 850
            k += 50
        except:
            break
    file.close()

def login():
    global screen_login,smallfont2,user_text
    file = open("Database\\Data.csv","a+")
    screen_login = pygame.display.set_mode()
    pygame.display.toggle_fullscreen()
    screen_login.fill((0,175,0))
    capt = pygame.display.set_caption("MiniGolf")
    done = False
    smallfont2 = pygame.font.SysFont("Corbel", 55)
    user_text = ""
    while not done:
        mouse = pygame.mouse.get_pos()
        if 1880<=mouse[0]<=1920 and 0<=mouse[1]<=40:
            cross = smallfont2.render("X",True,(255,0,0))
        else:
            cross = smallfont2.render("X",True,(255,255,255))
        surface = smallfont2.render(user_text,True,(255,255,255))
        init_display = smallfont2.render("Please Enter your Name :-", True, (255,255,255))
        screen_login.blit(init_display,(1920//2 - 230, 1080//2 - 90))
        screen_login.blit(surface,(1920//2 - 100,1080//2 - 30))
        screen_login.blit(cross,(1880,0))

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
                user_text = user_text.replace(user_text,user_text2)
                screen_login.fill((0,175,0))
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                done = True
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                if user_text:
                    file.seek(0)
                    reader = csv.reader(file)
                    flag = 0
                    for line in reader:
                        try:
                            if line[0].upper() == user_text.strip().upper():
                                flag = 1
                                break
                        except IndexError:
                            continue
                        except:
                            break
                    if flag == 0:
                        file.seek(0)
                        writer = csv.writer(file)
                        message = smallfont2.render("Welcome "+user_text+"!",True,(255,255,255))
                        screen_login.fill((0,175,0))
                        screen_login.blit(message,(1920//2 - 200,40))
                        writer.writerow([user_text.strip(),"0","game"])
                        done1 = False
                        while not done1:
                            screen_login.blit(message,(1920//2 - 200,40))
                            for event2 in pygame.event.get():
                                if event2.type == pygame.KEYDOWN and event2.key == pygame.K_RETURN:
                                    done = True
                                    done1 = True
                                    file.close()
                                    play(user_text)
                                if event2.type == pygame.QUIT:
                                    done = True
                                    done1 = True
                            pygame.display.update()
                        file.close()

                    else:
                        file.seek(0)
                        message = smallfont2.render("Welcome Back "+user_text+"!",True,(255,255,255))
                        message1 = smallfont2.render("Current Leaderboard :-",True,(255,255,255))
                        screen_login.fill((0,175,0))
                        screen_login.blit(message,(1920//2 - 300,40))
                        done1 = False
                        while not done1:
                            screen_login.blit(message,(1920//2 - 300,40))
                            screen_login.blit(message1,(1920//2 - 300,100))
                            leaderboard()
                            for event2 in pygame.event.get():
                                if event2.type == pygame.KEYDOWN and event2.key == pygame.K_RETURN:
                                    done = True
                                    done1 = True
                                    file.seek(0)
                                    reader = csv.reader(file)
                                    for row in reader:
                                        det = ""
                                        try:
                                            if row[0].upper() == user_text.strip().upper():
                                                if row[2] == "game":
                                                    det = "game"
                                                if row[2] == "hole2":
                                                    det = "hole2"
                                                if row[2] == "hole3":
                                                    det = "hole3"
                                                if row[2] == "hole4_1":
                                                    det = "hole4_1"
                                                if row[2] == "hole4_2":
                                                    det = "hole4_2"
                                                if row[2] == "hole4_3":
                                                    det = "hole4_3"
                                                if row[2] == "hole4_4":
                                                    det = "hole4_4"
                                                if row[2] == "DONE":
                                                    det = "game"
                                                break
                                        except IndexError:
                                            continue
                                        except:
                                            break
                                    file.close()
                                    if det == "game":
                                        play(user_text)
                                    if det == "hole2":
                                        hole2(user_text)
                                    if det == "hole3":
                                        hole3(user_text)
                                    if det == "hole4_1":
                                        hole4_1(user_text)
                                    if det == "hole4_2":
                                        hole4_2(user_text,int(row[1]))
                                    if det == "hole4_3":
                                        hole4_3(user_text,int(row[1]))
                                    if det == "hole4_4":
                                        hole4_4(user_text,int(row[1]))
                                    
                                if event2.type == pygame.QUIT:
                                    done = True
                                    done1 = True
                            pygame.display.update()
                        file.close()
                else:
                    continue


            if event.type == pygame.MOUSEBUTTONDOWN:
                if 1880<=mouse[0]<=1920 and 0<=mouse[1]<=40:
                    done = True


        pygame.display.update()
    file.close()

#OPENING SCREEN
done = False

#declaring a while loop to check if the user has QUIT the program
while not done:

    #drawing the required objects on the OPENING SCREEN
    pygame.draw.rect(screen,(0,175,0),[0,0,1920,1080])
    screen.blit(text1,(900,530))                          #<Play> button
    screen.blit(text2,(895,590))                          #<Close> button

    #initialising an event logger
    for event in pygame.event.get():

        #getting the position of the mouse for the buttons on the screen
        mouse = pygame.mouse.get_pos()

        #checking if the user has clicked on the button <Play>
        if(900<=mouse[0]<=949 and 530<=mouse[1]<=579):
            if(event.type == pygame.MOUSEBUTTONDOWN):

                #closing the OPENING SCREEN and calling def play()
                done = True
                screen.fill((0,175,0))
                login()
                break

        #checking if the user has clicked on the button <Close>
        if(895<=mouse[0]<=1000 and 590<=mouse[1]<=650):
            if(event.type == pygame.MOUSEBUTTONDOWN):

                #closing the OPENING SCREEN
                done = True

        #closing the opening screen if the user clicks on the "X" button from the taskbar
        if(event.type == pygame.QUIT):
            done = True

    #getting the position of the mouse
    mouse = pygame.mouse.get_pos()

    #checking if the user hovers the mouse over <Play> or <Close> and changing the colour of the button to Red
    if(900 <= mouse[0] <= 949 and 530 <= mouse[1] <= 579):
        text11 = smallfont.render("< Play >", True, (255, 0, 0))
        screen.blit(text11, (900, 530))

    if(895 <= mouse[0] <= 1000 and 590 <= mouse[1] <= 650):
        text22 = smallfont.render("< Close >", True, (255, 0, 0))
        screen.blit(text22, (895, 590))
    
    #updating the display after each iteration
    pygame.display.flip()