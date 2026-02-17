from math import ceil

def ssum(n):
    if n==0:
        return 0
    return n+ssum(n-1)

# print(ssum(5))

def grid_paths(i, j):
    if i==1 or j==1:
        return 1
    return grid_paths(i-1,j)+grid_paths(i,j-1)
    
def count_partitions(n,m):
    if m==0 and n<0:
        return 0
    if n==0:
        return 1
    return count_partitions(n,m-1)+ count_partitions(n-m, m)#the recursuve call of the function can be seen as accounting for some subset of the total solutions

def factorial(n):
    ## base case ##
    if n==0:
        return 1
    ## recursion case ##
    else:
        return n*factorial(n-1)
# print(factorial(5))

def binomial(n, k):
    if k==0 or k==n:
        return 1
    else:
        return binomial(n-1, k)+binomial(n-1, k-1)
    
def fast_binomial(n, k):
    return factorial(n)//factorial(k)//factorial(n-k)

def even_faster_binomial(n, k):
    if k==0:
        return 1
    else:
        return n//k*even_faster_binomial(n-1, k-1)


new_tree = ('A', ('B', 'C'))

## recursive function to print leaves in new_tree ##
def print_leaves(tree):
    ## base case ##
    if isinstance(tree, str):
        print(tree)
    else:
        for child in tree:
            print_leaves(child)
print_leaves(new_tree)

## recursive function to add leaves to a list ##
def add_leaves(tree, leaves=None):
    if leaves == None:
        leaves = set()
    if isinstance(tree, str):
        leaves.add(tree)
    else:
        for child in tree:
            add_leaves(child, leaves)
    return leaves
print(add_leaves(new_tree))

def find_recursion_depth(n):
    if n==1:
        return 1
    else:
        return 1+find_recursion_depth(ceil(n/2))
print(find_recursion_depth(52))