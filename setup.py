#imports
import math
import pygame

#declaring a Ball object with required properties
class Ball:

    #declaring a function "move" to return the velocity and deceleration based on the Time interval (T)
    def move(T):
        '''
        Deciding the speed based on whether the speed is set while the power bar is getting filled or getting emptied'''


        T1 = math.floor(T)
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

        if(T1 in L1 or T1 in L4):
            u,a = 15,0.2
        if(T1 in L2 or T1 in L5):
            u,a = 11,0.1
        if(T1 in L3 or T1 in L6):
            u,a = 8,0.1

        return u,a

        '''
        a=int(T//3)
        for i in range(a+1):
            if i<=a<i+1:
                n=i
        if n%2==0:
            TIME=abs(T-3*n)
        elif n%2==1:
            TIME=abs(T-3*(n+1))

        if TIME>=0 and TIME<1:
            u,a=5,0.1

        elif TIME>=1 and TIME<2:
            u,a=8,0.1
        
        elif TIME>=2 and TIME<3:
            u,a=11,0.1

        return u,a
        '''

    
    #declaring a function "colour" to return a tuple of the RGB values of the colour required
    def colour():
        T = (255,255,255)
        return T

    #declaring a function "radius" to return an integer of the radius of the ball
    def radius():
        r = 10
        return r

    def plot(screen,t):
        ball = pygame.draw.circle(screen,Ball.colour(),t,Ball.radius())
        return ball


