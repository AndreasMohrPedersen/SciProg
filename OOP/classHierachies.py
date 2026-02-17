import math
class shapes:   
    def fatness(self):
        return 4*math.pi*self.area/self.perimeter**2

class circle(shapes):
    def __init__(self, r=None, x=None, y=None):
        self.radius=r
        self.x=x
        self.y=y
        # super().__init__()
        # shapes.__init__(self)
        
    def __str__(self):
        return f'Circle(radius={self.radius}, center_x={self.x}, center_y={self.y})'
    def area(self):
        self.area = math.pi*self.radius**2
        return self.area
    def perimeter(self):
        self.perimeter = 2*math.pi*self.radius
        return self.perimeter
    def contains(self, x,y):
        return  f'({self.x},{self.y}) contained in circle' if ((self.x + x)**2+ (self.y + y)**2)**0.5<self.radius else f'({self.x},{self.y}) not contained in circle'

circ = circle(5, 5, 5) #object of subclass circle with radii=1

print(circ.area())#prints area
print(circ.perimeter())#prints perimeter
print(circ.contains(5,9))
print(circ.fatness())

print(circ)
