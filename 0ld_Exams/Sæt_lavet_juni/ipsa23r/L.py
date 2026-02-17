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

#4/5 correct
def limited_sum(values, limit):
    # insert code
    subset_sums = []
    def subsetSums(values, l=0, r=len(values)-1, sum=0):
        # Print current subset
        if l > r:
                subset_sums.append(sum)
                return
        
        # subsets adding values[l] to sum
        subsetSums(values, l + 1, r, sum + values[l])
        
        # Subset excluding values[l]from sum
        subsetSums(values, l + 1, r, sum)
        return subset_sums 

    all_subsets_sums = sorted(subsetSums(values))
    
    for i in range(0,len(all_subsets_sums)-1):
        if all_subsets_sums[i]>limit:
                return all_subsets_sums[i-1]
    

values = eval(input())
limit = int(input())
print(limited_sum(values, limit))

# suggested solution get al right
# def limited_sum(values, limit):
#     # insert code
#     pass
# #> validate input
#     assert isinstance(values, list)
#     assert all(isinstance(value, int) for value in values)
#     assert all(0 <= value <= 1000 for value in values)
#     assert 1 <= len(values) <= 100
#     assert isinstance(limit, int)
#     assert 0 <= limit <= 20_000
# #< validate input
# #> solution
#     from functools import cache
#     @cache
#     def solve(k, limit):
#         if k == 0:
#             return 0
#         if values[k - 1] > limit:
#             return solve(k - 1, limit)
#         return max(solve(k - 1, limit), values[k - 1] + solve(k - 1, limit - values[k - 1]))
#     return solve(len(values), limit)
# #< solution
