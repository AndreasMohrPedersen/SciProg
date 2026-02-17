## divide, sort and merge##
def merge_sort(L):
    n = len(L)
    if n==1:
        return L[:]
    mid = n//2## rounds down
    return merge(merge_sort(L[:mid], L[mid:])) #merge is a function that merges two list

## merge_sort without recursion ##
from collections import deque
def merge_sort_iteration(L):
    Q = deque([x] for x in L) ## make L a deque. a generalization of a list which can be appended from both ends. more computationally efficient.
    while len(Q)>1:
        Q.appendleft(merge(Q.pop(), Q.pop()))
    return Q[0]

def merge(A,B):
    n = len(A)+len(B)
    C=n*[None]
    a,b = 0,0 #initial indexes for a, b
    for c in range(n):
        if a<len(A) and (b==len(B) or A[a]<B[b]):
            C[c]=A[a]
            a=a+1
        else:
            C[c]=B[b]
            b=b+1
    return C
    
# A = [1,4,5,8]
# B = [2,6,7,9]
# print(merge(A,B))

## Quick_sort method - recursive ##
from random import randint
def quick_sort(L):
    ## base case ##
    if len(L)==1:
        return L[:] #copy of L
    idx = randint(0, len(L)-1)
    pivot = L[idx]
    other = L[:idx]+ L[idx+1:]
    
    less_than_idx = [e for e in other if e<pivot]
    larger_than_idx = [e for e in other if e>=pivot]
    return quick_sort(less_than_idx) + [pivot] + quick_sort(larger_than_idx)

## recursive binary search ##
def recusive_binsearch(L, search_number):
    def search(low, high, search_number):
        mid = (high+low)//2
        if L[mid]==search_number:
            return mid## mid represent the index of the list
        elif L[mid]<search_number:
            return search(mid, high, search_number)
        else:
            return search(low,mid, search_number)
    return search(0, len(L)-1, search_number)
# L=[-4,-3,-2,-3,-2,-1,0,-1,0,1,2,1,0,-1,-2,-3,-2,-1,0,1,2,3,4,5,4,3,4,5,6]
# print(recusive_binsearch(L, 0))

## largest common divisor - slow ##
def find_largest_common_divisor(m,n):
    ## base case ##
    if m==n:
        return m
    elif m<n:
        return find_largest_common_divisor(m,n-m)
    else:
        return find_largest_common_divisor(m-n,n)
    
# print(find_largest_common_divisor(90,24))

## largest common divisor - fast ##
def gcd(m,n):
    if n==0:
        return m
    else:
        return gcd(n,m%n)
    
def gcd_one_line(m,n):
    return m if n==0 else gcd_one_line(n,m%n)
# print(gcd(90,24))

## permutations of list ##
def permutations(L):
    ## base case ##
    if len(L)==0:
        return [L[:]] ## valid for instances of elements in L(that is str,tuple,...)
    else:
        P=permutations(L[1:]) ## 1st element sliced
        return [p[i:]+L[:1]+p[:i] for p in P for i in range(len(L))]
# print(permutations(['a','b','c']))