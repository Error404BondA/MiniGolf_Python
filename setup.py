import math
class Ball:
    def move(T):
        if(T>0 and T<1):
            u,a = 25,0.1
            return u,a
    def prop2():
        pass
    def colour():
        T = (255,255,255)
        return T
    def radius():
        r = 10
        return r
    def prop3():
        pass
class Line:
    def move(timeint):
        if(timeint>0 and timeint <1):
            theta = 0.5*timeint
            cos = math.cos(theta)
            sin = math.sin(theta)
            return cos,sin