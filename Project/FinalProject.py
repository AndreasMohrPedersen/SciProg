from scipy.optimize import minimize
from random import random
import matplotlib.pyplot as plt
import numpy as np
#import matplotlib.tri as tri



def point_generator(n, scale): 
    return [(random()*scale,random()*scale) for _ in range(n)]

def sum_of_distances(x,*args):
    L = list(*args)
    return sum([((i[0]-x[0])**2+(i[1]-x[1])**2)**(0.5) for i in L])

def geometric_median(L):
    guess =[np.mean([i[0] for i in L]),np.mean([i[1] for i in L])]
    min = minimize(sum_of_distances,guess,args=L)
    return min.x, min.fun, guess


def geometric_plotter(L, plot_contour=False):
    
    xs = [i[0] for i in L]
    ys = [i[1] for i in L]
    
    guess = geometric_median(L)[2]
    median_x = geometric_median(L)[0][0]
    median_y = geometric_median(L)[0][1]
    
    for i in L:
        plt.plot([i[0],median_x],[i[1],median_y], "y:", ms = 10)
    
    
    plt.plot(xs,ys,"r.",ms = 10)
    
    plt.plot(median_x,median_y,"b.",ms = 20, label="median")
    
    if plot_contour:
        difference = (max(xs)-min(xs))*0.3
        grid_x = np.linspace(min(xs)-difference,max(xs)+difference,300)
        grid_y = np.linspace(min(ys)-difference,max(ys)+difference,300)
        
        median_grid = [[sum_of_distances((x,y),L) for x in grid_x] for y in grid_y]
        
        contour = plt.contour(grid_x,grid_y,median_grid)
        plt.clabel(contour, inline=True, fontsize=10)
    
    else:
        plt.plot(guess[0], guess[1], "*", color="orange", label = "guess")
        plt.legend()
        
    plt.show()

#the left_turn-function is borrowed from the convex hull handin
def left_turn(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1]) > 0
 
def two_geometric_medians(L):
    
    best_value = 0
    geometric_medians = []
    
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            
            left_points = []
            right_points = []
            
            for k in L:
                if k != L[i] and k != L[j]:
                    if left_turn(L[i],L[j],k):
                        left_points.append(k)
                    else:
                        right_points.append(k)
            
            if left_points:
                left_median, left_fun, left_guess = geometric_median(left_points)
                withpoint2 = right_points + [L[i],L[j]]
                right_median, right_fun, left_guess = geometric_median(withpoint2)
            
                minimum_value = left_fun + right_fun

                if best_value == 0 or best_value>minimum_value:
                    best_value = minimum_value
                    geometric_medians = [left_median, right_median]
                    left_side = left_points
                    right_side = withpoint2
                    
            if right_points:
                right_median, right_fun, right_guess = geometric_median(right_points)
                withpoint1 = left_points + [L[i],L[j]]
                left_median, left_fun, left_guess= geometric_median(withpoint1)
            
                minimum_value = left_fun + right_fun 
                
                if best_value == 0 or best_value>minimum_value:
                    best_value = minimum_value
                    geometric_medians = [left_median,right_median]
                    left_side = withpoint1
                    right_side = right_points
                    
    return geometric_medians, left_side,right_side

def bisectorplot(L):
    xs = [i[0] for i in L]
    ys = [i[1] for i in L]
    two_medians = two_geometric_medians(L)
    
    left_median = two_medians[0][0]
    left_pointset = two_medians[1]
    right_median = two_medians[0][1]
    right_pointset = two_medians[2]
    
    plt.plot(xs,ys,"r.")
    plt.plot(left_median[0],left_median[1],"b.",ms = 20)
    plt.plot(right_median[0],right_median[1],"b.",ms = 20)
    
    for i in left_pointset:
        plt.plot([i[0],left_median[0]],[i[1],left_median[1]], "y:", ms = 10)
    
    for i in right_pointset:
        plt.plot([i[0],right_median[0]],[i[1],right_median[1]], "y:", ms = 10)
        
    difference = max((max(xs)-min(xs)),(max(ys)-min(ys)))*0.3
    
    grid_x = np.linspace(min(min(xs),min(ys))-2*difference,max(max(xs),max(ys))+2*difference,30)
    
    def linfun(x):
        a = (left_median[1]-right_median[1])/(left_median[0]-right_median[0])
        b = left_median[1]-a*left_median[0]
        return a*x+b
    
    plt.plot(grid_x,linfun(grid_x),'b:')
    
    center_between_medians = (min(left_median[0],right_median[0])+np.abs(left_median[0]-right_median[0])/2,min(left_median[1],right_median[1])+np.abs(left_median[1]-right_median[1])/2) 
    
    vector_between_medians = (left_median[0]-right_median[0],left_median[1]-right_median[1])
    
    def bisector(x):
        return center_between_medians[1]-(vector_between_medians[0]*(x-center_between_medians[0]))/vector_between_medians[1]
    
    plt.plot(grid_x,bisector(grid_x),'b-')
    plt.plot(center_between_medians[0],center_between_medians[1],"g.",ms = 10)
    
    plt.xlim(min(xs)-difference,max(xs)+difference)
    plt.ylim(min(ys)-difference,max(ys)+difference)
    
    plt.show()

### 2 points ### 
two_points = point_generator(2,10)
geometric_plotter(two_points)
geometric_plotter(two_points, plot_contour=True)

### 3 points ### 
three_points = point_generator(3,10)
geometric_plotter(three_points)
geometric_plotter(three_points, plot_contour=True)
bisectorplot(three_points)

### 15 points ### 
fifthteen_points = point_generator(15,10)
geometric_plotter(fifthteen_points)
geometric_plotter(fifthteen_points, plot_contour=True)
bisectorplot(fifthteen_points)