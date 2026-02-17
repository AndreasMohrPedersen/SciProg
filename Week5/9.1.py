"""
We call a list L = [x1, ..., xn] bitonic, if there exists a k, 1 < k < n, such that
        
        x1 > x2 > ··· > x{k-1} > xk < x{k+1} < ··· < xn,

i.e. xk is the minimum of the list. Write a method bitonic_min that given a bitonic list, 
returns the minimum of the list. Your implementation should use binary search (i.e. you 
cannot use the Python builtin min function).

Example. bitonic_min([10, 7, 4, 2, 3, 5, 9, 11, 13, 15]) should return 2.
"""
bitonic_list = [25,20,12,10, 7, 4, 3, 5, 9, 11, 13, 15]

def bitonic_min(L, low, high):
    mid = (high+low) // 2
    if L[mid]<L[mid+1] and L[mid]<L[mid-1]:
        return L[mid] #returns minimum
    elif L[mid]>L[mid+1]:
        return bitonic_min(L, mid+1, high)# minimum must be in upper half of list
    elif L[mid]>L[mid-1]:
        return bitonic_min(L, low, mid-1)# minimum must be in lower part of list

print(bitonic_min(bitonic_list, 0, len(bitonic_list)-1))