"""
HANDIN 7

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution:
    We initially considered if the convex_hull algorithm could be constructed recursively
    as the problem seemed well suited for such an approach. However we unable to implement it
    and instead opted for a loop based approach although this is a bit less compact.
     
    As stated in the exercise description we cannot have a in CH is on a 
    straight line between two other points of CH. To accommodate this we had to change
    the left_turn point to return two only if the cross product is bigger than 
"""

from random import random
import matplotlib.pyplot as plt
from time import time

n = 20


class TwoManyPoints(Exception):
    pass

def random_points(n):
    try:
        if 1<=n<= 100:
            return [(round(random(),5), round(random(),5)) for i in range(n)]
        else :
            raise TwoManyPoints
    
    except TwoManyPoints:
        print("Too many points")

points = random_points(n)


def left_turn(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1]) > 0


def convex_hull(points):
    '''Assumes points is a list of at least 3 points, and that every
    point has two coordinates.
    
    Returns a list of points CH, which are the convex points in
    clockwise order, starting from the lexicographically smallest point.
    
    Examples:
    >>> convex_hull([(3,2), (1,1), (2,3), (2,2), (1.5, 2.25), (2.5, 2.25), (2, 1.25), (1, 1.5)])
    [(1, 1), (1, 1.5), (2, 3), (3, 2), (2, 1.25)]
    >>> convex_hull([(3,2),(2,1),(3,3)])
    [(2, 1), (3, 3), (3, 2)]
    >>> convex_hull([(3,2),(2,1),(3,3),(3,2)])
    [(2, 1), (3, 3), (3, 2)]
    >>> convex_hull([(3,2),(2,1)])
    Traceback (most recent call last):
        ...
    AssertionError
    >>> convex_hull([(4,1),1,(5,6),(6,5)])
    Traceback (most recent call last):
        ...
    AssertionError
    '''
    assert isinstance(points,list)
    assert len(points) > 2
    for point in points:
        assert isinstance(point,tuple)
        assert len(point) == 2
    
    sorted_points = sorted(list(set(points)))
    # Ill make it a dictionary in order to remove things i the loop
    sorted_dictionary_bottom = set(sorted_points)   
    sorted_dictionary_top = set(sorted_points)
    
    # Bottom
    i = 0
    while i < len(sorted_points):
        j = i+1
        while i<j<len(sorted_points):
            if sorted_points[j]==sorted_points[-1]:
                break
            k = j+1
            while j<k<len(sorted_points):
                if  left_turn(sorted_points[i],sorted_points[j],sorted_points[k]) == True: 
                    k+=1  
                    if k == len(sorted_points) :
                        j += 1
                
                elif  left_turn(sorted_points[i],sorted_points[j],sorted_points[k]) == False:
                    sorted_dictionary_bottom.discard(sorted_points[j])
                    j = k
                    break
        i+=1        
    
    # Top 
    i = 0
    while i < len(sorted_points):
        j = i+1
        while i<j<len(sorted_points):
            if sorted_points[j]==sorted_points[-1]:
                break
            k = j+1
            while j<k<len(sorted_points):
                if  left_turn(sorted_points[j],sorted_points[i],sorted_points[k]) == True: 
                    k+=1  
                    if k == len(sorted_points) :
                        j += 1
                    
                elif  left_turn(sorted_points[j],sorted_points[i],sorted_points[k]) == False:
                    sorted_dictionary_top.discard(sorted_points[j])
                    j = k
                    break
        i+=1       
     
    CH = sorted(sorted_dictionary_top)+sorted(sorted_dictionary_bottom)[1:-1][::-1]
    return CH

CH = convex_hull(points)



def plot_hull(points,polygon): 
    polygon.append(polygon[0])
    plt.plot([i[0] for i in points], [i[1] for i in points],'go')
    plt.plot([i[0] for i in polygon],[i[1] for i in polygon],'-r')    
    return plt.show()



plot_hull(points,CH)

import doctest 
doctest.testmod(verbose= True)