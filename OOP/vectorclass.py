from math import sqrt
class vector2d:
    def __init__(self, x=None, y=None):
        self.x = x
        self.y = y

    def length(self):
        return sqrt(self.x**2+self.y**2)
    
# The add methods: two ways of defining addition of vectors??
    def add(self, other):# does this method work?
        self.x += other.x
        self.y += other.y
    
    def __add__(self, other): ## calls + operator
        return vector2d(self.x+other.x, self.y+other.y)
        
    def mult(self, factor):
        return vector2d(self.x*factor, self.y*factor)
    
    def dot(self, other):
        return self.x*other.x + self.y*other.y
    
    def __mul__(self, other):#calls * operator
        if isinstance(other, int) or isinstance(other, float):
            return self.mult(other)
        if isinstance(other, vector2d):
            return self.dot(other)
    
    def __rmul__(self, factor):
        if isinstance(factor, int) or isinstance(factor, float):
            return self.mult(factor) 
        
    def __repr__(self):
        return f'({self.x}, {self.y})'

v = vector2d(2,2)
u = vector2d(3,3)

print(f'v: {v}')
print(f'u: {u}')

# length:
print(u.length())

# __add__:
print(v+u)
print(v.__add__(u))

# __mul__:
print(v*2)#calls __mul__
print(v.mult(2))
print(v*u)#__mul__
print(v.dot(u))
print()

#rmul
print(2*v)#__rmul__
print(u*v)