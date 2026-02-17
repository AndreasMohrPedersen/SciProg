'''
    DECREASING

    Report all indices (i, j) of positive entries in an n x n matrix in 
    decreasing order of the values of the entries of the matrix, where i is the 
    row index and j is the column index, 0 <= i < n and 0 <= j < n.

    E.g., for the matrix

         3  5  0
        -1  7  2
        -2  1  0
    
    there are five positive entries 7 5 3 2 1, and the output should consist 
    of the corresponding five indices (1, 1) (0, 1) (0, 0) (1, 2) (2, 1).

    Input:  A single line with a list-of-lists of integers representing a matrix.
            It is guaranteed that all positive entries are distinct, and that it
            is an n x n matrix, for 1 <= n <= 10

    Output: All entries (i, j) in the matrix containing a positive value in 
            decreasing value order, one pair per line. 

    Example: 

      Input:  [[3, 5, 0], [-1, 7, 2], [-2, 1, 0]]

      Output: (1, 1)
              (0, 1)
              (0, 0)
              (1, 2)
              (2, 1)

      The largest positive value is 7 at (1, 1), followed by 5 at (0, 1), ...

    Note: The below code already reads the matrix.
'''


matrix = eval(input())
# insert code
pass
# matrix = [[3, 5, 0], [-1, 7, 2], [-2, 1, 0]]
a = []
for i, row in enumerate(matrix):
        for j, column in enumerate(row):
                a.append((column, i, j))
sorted_list = sorted(a, key=lambda x:x[0], reverse=True)
for element in sorted_list:
        if element[0]>0:
                print((element[1], element[2]))