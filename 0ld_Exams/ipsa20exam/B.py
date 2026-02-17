'''
    COUNT

    Print the numbers 1 2 ... n

    Input:

        A single line with an integer n, where 1 <= n <= 1000

    Output:

        A single line with the integers 1, 2, 3, ..., n,
        in increasing order separated by space.

    Example:

      Input:  7

      Output: 1 2 3 4 5 6 7
'''

pass  # write your code here
n = int(input())
# n  =10
# nlist=[i+1 for i in range(n)]#gives result in list
# res = f''
# for i in nlist:
#     if i<len(nlist):
#         res+= f'{i} '
#     elif i == nlist[-1]:
#         res+= f'{i}'
# print(res)

print(*[i+1 for i in range(n)])