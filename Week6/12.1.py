from math import pi, sqrt, sin

class shape():
    def fatness(self):
        return 4*pi*self.area/self.perimeter**2

#subclass circle
class circle(shape):
    def __init__(self, radii, center_x, center_y, x, y):
        self.radii = radii
        self.center_x = center_x
        self.center_y = center_y
        self.x = x
        self.y = y
               
    def circle_area(self):
        self.area = pi*self.radii**2
        return self.area
    
    def circle_perimeter(self):
        self.perimeter = 2*pi*self.radii
        return self.perimeter
    
    def contains(self):
        self.dist_from_center = sqrt((self.x-self.center_x)**2+(self.y-self.center_y)**2)
        if self.dist_from_center < self.radii:
            return f"({self.x},{self.y}) contained in circle"
        else:
            return f"({self.x},{self.y}) not contained in circle"
        
    def __str__(self):
        return f"Circle(radius={self.radii}, center_x={self.center_x}, center_y={self.center_y})"

# class triangle(shape):
#     def __init__(self, x0, y0, x1, y1, x2, y2):#assuming that x0 and x1 forms the bottomline
#         self.x0 = x0
#         self.y0 = y0 
#         self.x1 = x1 
#         self.y1 = y1 
#         self.x2 = x2 
#         self.y2 = y2
                        
#     def triangle_area(self):
#         self.bottomline = sqrt((self.x1-self.x0)**2+(self.y1-self.y2)**2)
#         self.angle = 
#         self.height = sin(self.angle)*)
#         self.area = (self.height*self.bottomline)/2
#         return self.area
    
#     def triangle_perimeter(self):
#         self.perimeter = 2*pi*self.radii
#         return self.perimeter
    
#     def contains(self):
#         self.dist_from_center = sqrt((self.x-self.center_x)**2+(self.y-self.center_y)**2)
#         if self.dist_from_center < self.radii:
#             return f"({self.x},{self.y}) contained in circle"
#         else:
#             return f"({self.x},{self.y}) not contained in circle"
        
#     def __str__(self):
#         return f"Circle(radius={self.radii}, center_x={self.center_x}, center_y={self.center_y})"

circ = circle(5, 5, 5, 5, 9) #object of subclass circle with radii=1

print(circ.circle_area())#prints area
print(circ.circle_perimeter())#prints perimeter
print(circ.contains())
print(circ.fatness())

print(circ)

