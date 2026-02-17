"""
Create a function argmin(L) that returns the index of the minimum element in a list L. 
If the minimum occurs multiple times in L the index of the first occurrence should be 
returned. If L is empty, None should be returned. E.g., argmin([3, 7, 5, 4, 2, 9, 10, 2, 8]) 
should return 4, since 2 is the minimum in the list and its first occurrence is at index 4.

Note: The module numpy has a function numpy.argmin providing this functionality for non-empty lists.
"""
L = [3, 7, 5, 4, 2, 9, 10, 2, 8]
empty = []

def argmin(L):
    if len(L) == 0:
        return 0
    else:
        return [i for i in range(len(L)) if L[i]==min(L)][0]
    #return [ None if len(L) == 0 else i for i in range(len(L)) if L[i]==min(L)]#not working      
        

print(argmin(L))