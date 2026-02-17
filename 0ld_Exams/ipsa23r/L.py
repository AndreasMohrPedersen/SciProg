'''
    LIMITED SUM

    Your task is to implement a function limited_sum(values, limit) that
    returns the maximum sum of a subset of values such that the sum is
    less than or equal to limit. The values and limit are assumed to be 
    non-negative integers. E.g., for values = [7, 5, 13, 11, 19] and limit = 28, 
    the largest sum less than or equal to the limit is 26 = 7 + 19.

    Input:  The first line contains a Python list values with at most 100 
            non-negative integers. The second line contains a non-negative
            integer limit <= 20_000.

    Output: The result of calling limited_sum(values, limit).

    Example:

      Input:  [7, 5, 13, 11, 19]
              28

      Output: 26

    Note: The below code already handles reading the input and printing
          the result of calling limited_sum(values, limit).
'''
from functools import cache
def memoize(f):
    # answers[args] = f(*args)
    answers = {}
    def wrapper(*args):
        if args not in answers:
            answers[args] = f(*args)
        return answers[args]
    return wrapper

def limited_sum(values, limit):
## second solution - rewritten ##
    @memoize
    # @cache
    def solve(k, limit):  #value= value to hit from the sum of a given subset, k=length of the list to find subsets of
        if k == 0:
            return 0 ## if length of list becomes 0 return 0
        if values[k-1]>limit:#if last element in values greater than limit, remove and call function again 
            return solve(k-1, limit)
        return max(solve(k-1, limit), values[k-1] + solve(k-1, limit-values[k-1]))##return max of solve() for k-1 with and without the last element
    return solve(len(values), limit)

values = eval(input())
limit = int(input())
print(limited_sum(values, limit))


# gerts solve())
# calcs value of all subset up to limit##
# def solve(k, limit):
#         if k == 0:
#             return 0
#         if values[k - 1] > limit:
#             return solve(k - 1, limit)
#         return max(solve(k - 1, limit), values[k - 1] + solve(k - 1, limit - values[k - 1]))