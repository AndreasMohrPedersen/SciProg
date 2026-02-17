'''
    SUBSET

    Your task is to write a function subset(values, k, n), that given
    a sorted list of distinct positive integer values and two positive
    integers k and n, determines if there exists a subset of values of
    size k and with sum n. If a solution exist, the lexicopgraphically
    smallest list with a solution should be returned.
    If no solution exist, False should be returned.

    Input:  A single line with a Python expression calling subset,
            with len(values) <= 40 and each value <= 1000.

    Ouput:  The result of evaluating the expression.

    Example:

      Input:  subset([2, 3, 5, 7, 9, 14, 17], 3, 19)

      Output: [2, 3, 14]

      Five subsets achieve sum 19:
      
          [2, 17] [5, 14] [2, 3, 14] [3, 7, 9] [2, 3, 5, 9] 

      Among the two solutions with three elements, [2, 3, 14] is
      lexicographically smaller than [3, 7, 9].

    Note: The below code already handles the input and output.
'''


def subset(values, k, n):
    # insert code
    pass
    def generate_subsets(values):
        if values==[]:
            return [[]]
        L = generate_subsets(values[1:])
        return L + [[values[0]] + y for y in L]
    
    all_subsets = generate_subsets(values)
    subsets_of_length_k = []
    for i in all_subsets:
        if len(i)==k:
            subsets_of_length_k.append(i)
            
    subset_sums = [sum(i) for i in subsets_of_length_k]
    solutions=[]
    for i in range(len(subsets_of_length_k)):
        if subset_sums[i]==n:
            solutions.append(subsets_of_length_k[i])
    sorted_solutions = sorted(solutions)
    if sorted_solutions ==[]:
        return False
    return sorted_solutions[0]

print(eval(input()))
# print(subset([2, 3, 5, 7, 9, 14, 17], 3, 19))

