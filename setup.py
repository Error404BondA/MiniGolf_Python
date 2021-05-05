#imports
import math

#declaring a Ball object with required properties
class Ball:

    #declaring a function "move" to return the velocity and deceleration based on the Time interval (T)
    def move(T):
        if(T>0 and T<1):
            u,a = 5,0.1
            return u,a
        
        if(T>=1 and T<2):
            u,a = 10,0.1
            return u,a

        if(T>=2 and T<2.5):
            u,a = 14,0.1
            return u,a

        if(T>=2.5 and T<3):
            u,a = 17,0.1
            return u,a

        if(T>=3):
            u,a = 18,0.1
            return u,a
    
    #declaring a function "colour" to return a tuple of the RGB values of the colour required
    def colour():
        T = (255,255,255)
        return T

    #declaring a function "radius" to return an integer of the radius of the ball
    def radius():
        r = 10
        return r