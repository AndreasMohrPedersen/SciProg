'''
    SAFE DISTANCE

    Your task is to write a function safe_distance(target, vectors), where
    target is a point/tuple (x, y) and vectors is a list of distinct vectors,
    each a tuple (x, y).  The function should return the smallest Euclidean
    distance from target to a point in the plane that is a sum of a subset
    of the vectors. 

    For target = (9, 10) and vectors = [(2, -5), (3, 4), (7, 3)],
    the point closest to target is (10, 7) = (3, 4) + (7, 3) with
    distance sqrt((9 - 10) ** 2 + (10 - 7) ** 2) = sqrt(10) = 3.162.

    Input:  A single line with a Python tuple (target, vectors).
            target is an integer tuple (x, y), with -100 <= x <= 100
            and -100 <= y <= 100, and vectors is a list of distinct
            integer tuples (x, y), with len(vectors) <= 50 and 
            -10 <= x <= 10 and -10 <= y <= 10.

    Ouput:  Distance from target to a closest point in the plane that
            is the sum of a subset of vectors.  The distance should be
            printed with 3 decimals.

    Example:

       Input:  ((9, 10), [(2, -5), (3, 4), (7, 3)])
 
       Output: 3.162

    Note: The below code already handles the input and output.
'''
from math import sqrt
def memoize(f):
    answers = {}
    def wrapper(*args):
        if str(args) not in answers:
            answers[str(args)] = f(*args)
        return answers[str(args)]
    return wrapper

# target = (9, 10) 
# vectors = [(2, -5), (3, 4), (7, 3)]

## generate all sums of subsets##
##8.2##
# @memoize
# def subsets(L):
#     if L == []:
#         return [L[:]]
#     x = subsets(L[1:])
#     return x + [[L[0]] + y for y in x]

# # @memoize
# def safe_distance(target, vectors):
#     # insert code
#     subset_combinations = subsets(vectors)[1:]
  
#     new_subsets = []
#     for i in subset_combinations:
#         if len(i)==1:
#             new_subsets.append(i[0])
#         else:
#             new_subsets.append(tuple(zip(*i)))
    
#     for i in range(len(new_subsets)):
#         if isinstance(new_subsets[i][0], tuple):
#             new_subsets[i]=(sum(new_subsets[i][0]), sum(new_subsets[i][1]))
            
#     return min([sqrt((target[0]-i[0])**2+(target[1]-i[1])**2) for i in new_subsets])            
    
# print(safe_distance(target, vectors))

# target, vectors = eval(input())
# distance = safe_distance(target, vectors)
# print('%.3f' % distance)


## Gerts solutions ##
#> solution
import math
from functools import cache

# def safe_distance(target, vectors):
#     points = {(0, 0)}
#     for x, y in vectors:
#         points |= {(px + x, py + y) for px, py in points}
#     x, y = target
#     return math.sqrt(min((x - px) ** 2 + (y - py) ** 2 for px, py in points))

# def memoize(f):
#     answers = {}
#     def wrapper(*args):
#         if args not in answers:
#             answers[args] = f(*args)
#         return answers[args]
#     return wrapper

def safe_distance(target, vectors):
    x, y = target
    assert abs(x) <= 500 and abs(y) <= 500
    assert all(-10 <= x <= 10 and -10 <= y <= 10 for x, y in vectors)
    assert len(vectors) <= 50.
    assert len(vectors) == len(set(vectors))
#    @cache
    @memoize
    def solve(target, i):
        x, y = target
        if i == 0:
            return x ** 2 + y ** 2
        xi, yi = vectors[i - 1]
        return min(solve(target, i - 1), solve((x - xi, y - yi), i - 1))

    return math.sqrt(solve(target, len(vectors)))
#< solution

target, vectors = eval(input())
distance = safe_distance(target, vectors)
print('%.3f' % distance)
