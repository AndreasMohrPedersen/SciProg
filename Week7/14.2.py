import random
import numpy as np
import matplotlib.pyplot as plt

def left_turn(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1]) >= 0

""" a) """
class InvalidValue(Exception):
    pass

def random_points(n):
    try:
        if 0<=n and n<=100:
            return [(round(random.random(), 2), round(random.random(), 2)) for i in range(n)]
        else:
            raise InvalidValue
    except InvalidValue:
        return 'value out of range'

""" b) """
n = 6
listOfPoints = random_points(n)
polygonList = random_points(n)

def plot_hull(points, polygon):
    xs = [i[0] for i in points]
    ys = [i[1] for i in points]
    xsPoly = [i[0] for i in sorted(polygon)]
    ysPoly = [i[1] for i in sorted(polygon)]
    
    plt.plot(xs, ys, 'go')
    plt.plot(xsPoly, ysPoly, 'r-' )
    return plt.show()

print(plot_hull(listOfPoints, polygonList))



""" c) """