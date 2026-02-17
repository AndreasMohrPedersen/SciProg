"""
a) Make a function that can take any number of arguments, and returns the sum of the squares 
   of the values, i.e. square_sum(x1, x2, x3) returns x1 ** 2 + x2 ** 2 + x3 ** 2.

b) Given a list L, e.g. L = [1, 2, 3, 4], use your square_sum function to compute 
   the sum of squares of the values in L.

Hint. Use a * to indicate an arbitrary argument list.
"""
#### a) ####
def square_sum(*x):
    return sum([x**2 for x in x])

"""
using a for loop instead:
def square_sum(*x):
    listOfxs = []
    for x in x:
        listOfxs.append(x**2) 
    return sum(listOfxs)
"""

print(square_sum(1,2,3,4))

#### b) ####
def square_sum(*x): 
    return sum([x**2 for x in x])

L = [1, 2, 3, 4]
print(square_sum(*L))
print(*L) #* picks out elements from list 