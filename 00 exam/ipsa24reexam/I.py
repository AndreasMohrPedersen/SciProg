'''
    ZEROSUM

    Given a list of integers, find three integers in the list that sum to zero.

    Input:  A single line with n distinct integers separated by spaces, where
            3 <= n <= 5000 and each integer is in the range -10**10 to 10**10.
            It is guaranteed that the input contains a unique solution, i.e., 
            three exist integers x < y < z in the list such that x + y + z = 0.

    Output: A single line with the three integers that sum to zero, 
            separated by spaces and in increasing order.

    Example:

      Input:  -67 3 -11 -93 -32 7 9 -36 53 -12

      Output: -12 3 9
'''
## input ##
string_L = input().split()
L= tuple(int(i) for i in string_L)

## from lecture on dynamic programming ##
def memoize(f):
    # answers[args] = f(*args)
    answers = {}
    def wrapper(*args):
        if args not in answers:
            answers[args] = f(*args)
        return answers[args]
    return wrapper

## borrowed from: https://docs.python.org/3/library/itertools.html#itertools.combinations ##
@memoize
def combinations(iterable, r):
    pool = tuple(iterable)
    n = len(pool)
    if r > n:
        return
    indices = list(range(r))

    yield tuple(pool[i] for i in indices)
    while True:
        for i in reversed(range(r)):
            if indices[i] != i + n - r:
                break
        else:
            return
        indices[i] += 1
        for j in range(i+1, r):
            indices[j] = indices[j-1] + 1
        yield tuple(pool[i] for i in indices)


def func(L):
    new_L = combinations(L,3)
    for i in new_L:
        if sum(i)==0:
            return sorted(list(i))
print(*func(L))


## first attempt ##
# def func(L):
#     res = []
#     for i in L:
#         for j in L:
#             for k in L:
#                 if i+j+k==0 and sorted([i,j,k]) not in res:
#                     res.append(sorted([i,j,k])) 
#                     break
#     return res[0]
# print(*func(L))
