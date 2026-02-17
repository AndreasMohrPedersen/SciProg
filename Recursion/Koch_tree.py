import matplotlib.pyplot as plt
from math import sqrt
def koch_curves(p,q,depth=3):## p and q point sets 
    ## base case ##
    if depth == 0:
        return [p,q]
    
    ## create points for koch curve ##
    dx = q[0]-p[0]
    dy = q[1]-p[1]
    
    p1 = p[0] + 1/3 * dx, p[1] + 1/3 * dy
    p2 = p[0] + 1/2 * dx - 1/sqrt(12)*dy, p[1]+ dy/2 + 1/sqrt(12)*dx
    p3 = p[0] + 2/3 * dx, p[1] + 2/3 * dy
    
    return (koch_curves(p, p1, depth-1)[:-1]
            +koch_curves(p1, p2, depth-1)[:-1]
            +koch_curves(p2,p3, depth-1)[:-1]
            +koch_curves(p3,q,depth-1))
    
    
points = koch_curves((1,0), (0,0), depth=3)
# print(points)
xs,ys = zip(*points)

plt.subplot(aspect='equal')
plt.plot(xs,ys, 'r-')
plt.plot(xs,ys, 'k.')
plt.show()
