"""Assume you have a function f mapping integers to True and False, and there exists 
an integer x such that f(y) == False for y < x, and f(y) == True for y ≥ x. Write a 
function binary_search(f, low, high) that returns the smallest x where f(x) == True, 
provided f(low) == False and f(high) == True. The function should use binary search, 
like in Exercise 9.1 (bitonic minimum)."""

# Example. binary_search(lambda x: x * x >= 1000, 0, 1000) == 32 == ceil(sqrt(1000))

f=lambda x: x * x >= 1000

def binary_search(func, low, high):
    mid = (high+low) // 2
    if func(mid) == True and func(mid-1)==False:
        return mid
    if func(mid) == True:
        return binary_search(func, low, mid-1)
    if func(mid) == False:
        return binary_search(func, mid+1, high)
    
# print(binary_search(f, 0, 1000))

"""
Assume now f is a function from floats to floats that is strictly decreasing 
in an interval [low, x_min] and strictly increasing in the interval [x_min, high] 
for some real number x_min and integers low and high. Use your function binary_search 
to write a function local_min(f, low, high) that returns the smallest integer x in the 
range ]low, high] such that f(x) < f(x + 1), i.e. a local minimum of f.

Example. local_min(lambda x: (x - 3.5) ** 2 - 7 * x, -1000, 1000) returns 7."""
f_min = lambda x: (x - 3.5) ** 2 - 7 * x

def local_min(func, low, high):
    mid = (high+low) // 2 
    if func(mid)<func(mid+1) and func(mid)<func(mid-1):
        return mid
    if func(mid)>func(mid+1):
        return local_min(func, mid+1, high)
    if func(mid)>func(mid-1):
        return local_min(func, low, mid-1)

print(local_min(f_min, -1000, 1000))