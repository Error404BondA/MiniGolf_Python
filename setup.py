#imports
import math

#declaring a Ball object with required properties
class Ball:

    #declaring a function "move" to return the velocity and deceleration based on the Time interval (T)
    def move(T):
        '''
        Deciding the speed based on whether the speed is set while the power bar is getting filled or getting emptied'''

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
            u,a=10,0.1
        
        elif TIME>=2 and TIME<3:
            u,a=15,0.1

        return u,a


         


        '''
        if(T>0 and T<1):
            u,a = 4,0.1
            return u,a
        
        if(T>=1 and T<2):
            u,a = 7,0.1
            return u,a

        if(T>=2 and T<2.5):
            u,a = 10,0.1
            return u,a

        if(T>=2.5 and T<3):
            u,a = 12,0.1
            return u,a

        if(T>=3):
            u,a = 15,0.1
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




