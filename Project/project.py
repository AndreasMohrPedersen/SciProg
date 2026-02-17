from random import random
from scipy.optimize import minimize
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.tri as tri

"""part A"""
def generate_points(n ,scale):
    return [(random()*scale, random()*scale) for _ in range(n)]
random_points = generate_points(10, 1)

def sum_of_distances(q, *args):
    # total=0
    # for arg in args:
    #     for i in arg:
    #         total += ((i[0]-q[0])**2+(i[1]-q[1])**2)**0.5
    # return total
    total = [sum([((i[0]-q[0])**2+(i[1]-q[1])**2)**0.5 for i in arg]) for arg in args]
    return total[0]

def geometric_median(points):
    minimum = minimize(sum_of_distances, [np.mean([i[0] for i in points]),np.mean([i[1] for i in points])], args=points)
    return minimum.x, minimum.fun 

def plotting_func(L):
    # fig, ax = plt.subplots() #https://matplotlib.org/stable/gallery/images_contours_and_fields/contour_demo.html#sphx-glr-gallery-images-contours-and-fields-contour-demo-py
    
    """list of x- and y coordinates"""
    xs = [i[0] for i in L]
    ys = [i[1] for i in L]
    
    """x- and y coordinates for geometric median"""
    med_x = geometric_median(L)[0][0]
    med_y = geometric_median(L)[0][1]
    
    """plot from points to geometric median"""
    for i in L:
        plt.plot([i[0],med_x],[i[1],med_y], "y:", ms = 10)
    
    """plot points"""
    plt.plot(xs,ys,"r.",ms = 10)
    
    """plot geometric median"""
    plt.plot(med_x,med_y,"b.",ms = 20)
    
    """contour plots"""
    grid_x = np.linspace(min(xs)-0.1,max(xs)+0.1,300)
    grid_y = np.linspace(min(ys)-0.1,max(ys)+0.1,300)
    
    Med_grid = [[sum_of_distances((x,y),L) for x in grid_x] for y in grid_y]
    
    contour = plt.contour(grid_x,grid_y,Med_grid)
    plt.clabel(contour, inline=True, fontsize=10)
    plt.show()
    
plotting_func(random_points)

"""part B"""
"""calcs the cross product between two vectors to decide if points is on one side or the other"""
def left_turn(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1]) > 0
"""if equal points are added to the right(have to be considered)"""

def two_geometric_medians(points):
    current_qmin = 0
    two_point_list = [] #find out how to overwrite list
    # right_min_points = []
    """generate all combinations of lines"""
    for i in range(len(points)):
        # for j in range(i, len(points)-1):
        for j in range(i+1, len(points)):
            """make all possible lines and divide points """
            left_side = []
            right_side = []
            for k in points:
                if left_turn(points[i], points[j], k)== True:# need to take care of points on the line
                    left_side.append(k)
                else:
                    right_side.append(k)
            
            if left_side:
                med1, fun1 = geometric_median(left_side)
                withpoint2 = right_side + [points[i],points[j]]
                med2, fun2 = geometric_median(withpoint2)
            
                left_minimum = fun1 + fun2

                if current_qmin == 0 or current_qmin>left_minimum:
                    current_qmin = left_minimum
                    two_point_list = [med1,med2]
                    L_med1 = left_side
                    L_med2 = withpoint2
                    
            if right_side:
                med3, fun3 = geometric_median(right_side)
                withpoint1 = right_side + [points[i],points[j]]
                med4, fun4= geometric_median(withpoint1)
            
                right_minimum = fun3 + fun4 
                
                if current_qmin == 0 or current_qmin>right_minimum:
                    current_qmin = right_minimum
                    two_point_list = [med3,med4]
                    L_med1 = right_side
                    L_med2 = withpoint1
                    
    return two_point_list,L_med1,L_med2        
            
    #         if left_side == [] or right_side == []:## if all point to one side of line continue to next iteration
    #             continue
            
    #         left_q = geometric_median(left_side)
    #         right_q= geometric_median(right_side)
            
    #         """update optimum values of q1 and q2 if found """
    #         if current_qmins[0]==0 and current_qmins[1]==0 or left_q<current_qmins[0] and right_q<current_qmins[1]:
    #             current_qmins[0] = left_q
    #             current_qmins[1] = right_q
    #             left_min_points = left_side #find out how to overwrite list
    #             right_min_points = right_side #
                
    # return current_qmins, left_min_points, right_min_points 

two_medians = two_geometric_medians(random_points)

def bisectorplot(L):
    """lists of x- and y-coordinates in points"""
    xs = [i[0] for i in L]
    ys = [i[1] for i in L]
    
    left_median = two_medians[0][0]
    left_points = two_medians[1]
    right_median = two_medians[0][1]
    right_points = two_medians[2]
    print(f"leftpoints: {left_points}")
    print(f"rightpoints: {right_points}")
    
    """plot points + left and right geometric median"""
    plt.plot(xs,ys,"r.")
    plt.plot(left_median[0],left_median[1],"b.",ms = 20)
    plt.plot(right_median[0],right_median[1],"b.",ms = 20)
    
    """plot lines from points to left geometric median"""
    for i in left_points:
        plt.plot([i[0],left_median[0]],[i[1],left_median[1]], "y:", ms = 10)
    """plot lines from points to right geometric median"""
    for i in right_points:
        plt.plot([i[0],right_median[0]],[i[1],right_median[1]], "y:", ms = 10)
    
    """scale for plots """
    difference = max((max(xs)-min(xs)),(max(ys)-min(ys)))*0.3#maybe different name 
    print(f"difference: {difference}")
    
    grid_x = np.linspace(min(min(xs),min(ys))-2*difference,max(max(xs),max(ys))+2*difference,30)
    print(f"grid_x: {type(grid_x)}")
    
    "linear function between q-points"
    def linfun(x):
        a = (left_median[1]-right_median[1])/(left_median[0]-right_median[0])
        b = left_median[1]-a*left_median[0]#????
        return a*x+b
    
    plt.plot(grid_x,linfun(grid_x),'b:')
    
    """find center between q"""
    center_between = (min(left_median[0],right_median[0])+np.abs(left_median[0]-right_median[0])/2,min(left_median[1],right_median[1])+np.abs(left_median[1]-right_median[1])/2) 
    print(f"center_between: {center_between}")
    
    vector_between = (left_median[0]-right_median[0],left_median[1]-right_median[1])
    """bisector"""
    def bisector(x):
        return center_between[1]-(vector_between[0]*(x-center_between[0]))/vector_between[1]
    
    plt.plot(grid_x,bisector(grid_x),'b-')
    
    plt.plot(center_between[0], center_between[1],"g.",ms = 10)
    
    plt.xlim(min(xs)-difference,max(xs)+difference)
    plt.ylim(min(ys)-difference,max(ys)+difference)
    
    plt.show()

bisectorplot(random_points)