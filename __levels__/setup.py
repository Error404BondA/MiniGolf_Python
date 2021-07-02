#imports
import math
import pygame
import random
import csv


#declaring a Ball object with required properties
class Ball:
    global L1,L2,L3,L4,L5,L6,user_text
    L1 = []
    L2 = []
    L3 = []
    L4 = []
    L5 = []
    L6 = []
    for i in range(0,10**4):
        k1 = 2 + (i-1)*6
        L1.append(k1)
        k2 = 1 + (i-1)*6
        L2.append(k2)
        k3 = 0 + (i-1)*6
        L3.append(k3)
        k4 = 3 + (i-1)*6
        L4.append(k4)
        k5 = 4 + (i-1)*6
        L5.append(k5)
        k6 = 5 + (i-1)*6
        L6.append(k6)


   


    #declaring a function "move" to return the velocity and deceleration based on the Time interval (T)
    def move(T,u=0,box=False):
        '''
        Deciding the speed based on whether the speed is set while the power bar is getting filled or getting emptied'''

        if box==False:
            T1 = math.floor(T)
            
            if(T1 in L1 or T1 in L4):
                u,a = 15,0.2
            if(T1 in L2 or T1 in L5):
                u,a = 11,0.2
            if(T1 in L3 or T1 in L6):
                u,a = 8,0.2

            return u,a

        else:
            
            L=["Very Fast","Fast","Slow","Very Slow","Stop"]
            l=random.choice(L)
            if l==L[0]:
                u+=10
                a=0.2
                
            elif l==L[1]:
                u+=7
                a=0.2
                
                
            elif l==L[2]:
                u-=3
                a=0.2
                

            elif l==L[3]:
                u-=5
                a=0.2
                
            else:
                u-=u
                a=0.2
                

            return u,a

            
                    
                    
    
        

    
    
        
                
        

    #declaring a function "radius" to return an integer of the radius of the ball
    def radius():
        r = 10
        return r

    def plot(screen,t,user_text):
        file=open("Database\\Data.csv","r")
        reader=csv.reader(file)
        for row in reader:
            try:
                if row[0].upper()==user_text.strip().upper():
                    
                    T=eval(row[3])
                    
                    
            except IndexError:
                continue
            except:
                break
        ball = pygame.draw.circle(screen,T,t,Ball.radius())
        return ball,T


