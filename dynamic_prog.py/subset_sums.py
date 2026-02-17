def memoize(f):
    # answers[args] = f(*args)
    answers = {}
    def wrapper(*args):
        if args not in answers:
            answers[args] = f(*args)
        return answers[args]
    return wrapper

L = [2, 3, 8, 11, -1]

## Finds if there is a subset in L with value x and returns true ##
# def subset_sums(x,L):
#     ## base case ##
#     @memoize
#     def solve(value, k):  #value= value to hit from the sum of a given subset, k=length of the list to find subsets of
#         if k==0 and value == 0:
#             return True
#         if k==0 and value!=0:
#             return False
        ## the two if statements can also be represented as: ##
        # if k==0:
        #     return value ==0
        
#         return solve(value, k-1) or solve(value-L[k-1], k-1)
#     return solve(x, len(L))


## finds if there is a subset with values n, when elements of the subset can be both added and subtracted ##
def subset(values,n):#n is the target, values is the list
    ## base case ##
    @memoize
    def solve(i, n):  #n= target value to hit from the sum of a given subset, k=length of the list to find subsets of
        if i==0 and n == 0:
            return True
        if i==0 and n!=0:
            return False
        return solve( i-1, n) or solve( i-1, n-values[i-1]) or solve( i-1, n+values[i-1])
    return solve(len(values), n)
# gerts addition tothe above problem
# #> show all solutions (not part of problem)
# def all_subsets(values, n):
#     @cache
#     def solve(i, n):
#         if n == 0:
#             return [[]]
#         if i == 0:
#             return []
#         return (
#             solve(i - 1, n) +
#             [[*sol,  values[i - 1]] for sol in solve(i - 1, n - values[i - 1])] +
#             [[*sol, -values[i - 1]] for sol in solve(i - 1, n + values[i - 1])]
#         )

#     return solve(len(values), n)
# #< 



## subsets sum that also returns the subset ##
def subset_sums(x,L):
    @memoize
    def solve(value, k):
        ## base case ##
        if k == 0:
            if value == 0:
                return []
            else:
                return None
        solution = solve(value, k-1)
        if solution != None:
            return solution
        solution = solve(value-L[k-1], k-1)
        if solution != None:
            return solution + [L[k-1]]
        # solution = solve(value+L[k-1], k-1)possibly does the same as gerts code
        # if solution != None:
        #     return solution + [L[k-1]]
        return None
    return solve(x, len(L))

print(subset_sums(11, L))
