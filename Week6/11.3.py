from math import sqrt

class vector2d:
    def __init__(self, x, y): #constructors
        self.x = x
        self.y = y
        
    def length(self):
        self.lenVec = sqrt(self.x**2+self.y**2)
        return self.lenVec
    
    def add(self, other):
        self.x += other.x
        self.y += other.y
    
    def __add__(self, other):
        return vector2d(self.x+other.x, self.y + other.y)
    
    def mult(self, factor):
        return vector2d(self.x * factor , self.y * factor)
    
    def dot(self, other):
        return self.x*other.x+self.y*other.y
    
    def __mult__(self, other):
        if isinstance(other, int) or isinstance(other, float):
            return self.mult(other)
        if isinstance(other, vector2d):
            return self.dot(other)
    
    def __rmult__(self, other):
        if isinstance(other, int) or isinstance(other, float):
           return self.mult(other)
       
    def __repr__(self):
        return f'({self.x}, {self.y})'

v = vector2d(2,2)
u = vector2d(3,3)
# print(v.__rmult__(2))