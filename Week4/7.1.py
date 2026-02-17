"""
a) Write a function average_two(x, y) that computes the average of x and y, i.e. (x + y )/2.
b) Write a function list_average(L) that computes the average of the numbers in the list L.
c) Write a function average(x1, ..., xk) that takes an arbitrary number of arguments 
   (but at least one) and computes the average of x1, ..., xk.

Hint. Use a * to indicate an arbitrary argument list.
"""
#### a) ####
def average_two(x,y):
    return (x+y)/2

# print(average_two(5,7))

#### b) ####
L1 = [1,2,3,4,5,6]

def list_average(L):
    return sum(L)/len(L)
# print(list_average(L1))

#### c) ####

def average(*x):
    return sum(x)/len([*x])

print(average(6, 4, 5, 9, 78, 1)) 