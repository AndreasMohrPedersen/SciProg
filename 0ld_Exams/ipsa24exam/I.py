'''
    FLIPPING

    Consider a grid of size n x n, where each cell is either empty '.' or
    occupied 'x'.  You task is to perform d simulation steps. In each step a
    grid cell becomes 'x' if an odd number of neighboring cells on the grid 
    (up, down, left, right) are marked 'x' before the step. Otherwise,
    the cell becomes '.'. E.g., the below illustrates two simulation steps:

        .....       .....       ..x..
        .....       ..x..       .....
        ..x..  -->  .x.x.  -->  x...x
        .....       ..x..       .....
        .....       .....       ..x..
    
    Input:  First line an integer n (1 <= n <= 25), the size of the grid.
            The second line an integer d (1 <= d <= 10), the number of steps.
            The next n lines contains the grid, each line consisting of n 
            characters, which are either '.' or 'x'.

    Output: The grid after performing d simulation steps.

    Example:

      Input:  5
              2
              .....
              .....
              ..x..
              .....
              .....

      Output: ..x..
              .....
              x...x
              .....
              ..x..
'''
n = int(input())
d = int(input())
grid = [list(input()) for _ in range(n)]

# n, d = 5, 2
# string_grid = ['.....','.....','..x..','.....','.....']
# grid = [list(i) for i in string_grid]


## function returns 0 if all spaces around is False(that is no xs) 
## returns 1 if one of the spaces are occupied by an x
def sum_of_neighbours(grid, i, j):
    list_of_sums=sum(grid[i+di][j+dj]=='x' 
                     for di,dj in [(-1,0), (1,0), (0,-1), (0,1)]
                     if 0<=i+di<len(grid) and 0<=j+dj<len(grid[i]))
    return list_of_sums
    
# print([[sum_of_neighbours(grid, i, j) for j in range(n)] for i in range(n)])
# print(grid[0][0]=='.')
# print(grid[0][0]=='x')

## we now do recursion d-times
for _ in range(d):
	grid = [['.' if sum_of_neighbours(grid, i, j)%2==0 else 'x' for j in range(n)] for i in range(n)]

for line in grid:
    print(''.join(line))

##### first attempt #####

# # insert code
# pass
# list_of_xs = []
# ## find x coordinates ##
# for i, L in enumerate(grid):
#     for j, M in enumerate(L):
#         if M=='x':
#             list_of_xs.append((i,j))
# ## find point to check around x ##
# list_of_points_to_check = []
# for element in list_of_xs:
#     list_of_points_to_check.append([(element[0]-1, element[1]), (element[0]+1, element[1]), (element[0], element[1]+1) ,(element[0], element[1]-1)])


# def simulate(point, d, grid):
#     ##points around x##
#     if d==0:
#         return
    
#     up = (point[0]-1, point[1])
#     down = (point[0]+1, point[1])
#     right = (point[0], point[1]+1)
#     left = (point[0], point[1]-1)
#     ## check points around these point##
#     points_around_x = [up, down, right, left]
#     total = 0
#     for i in range(len(points_around_x)):
#         if grid[points_around_x[i][0]][points_around_x[i][1]] == 'x':
#             grid[points_around_x[i][0]][points_around_x[i][1]] = '.'
#             total+=1
#     # total = sum(points_around_x)
#     if total % 2 != 0:
#         grid[point[0]][point[1]]= 'x'
#     else:
#         grid[point[0]][point[1]]= '.'
        
#     simulate(up, d-1, grid)
#     simulate(down, d-1, grid)
#     simulate(right, d-1, grid)
#     simulate(left, d-1, grid)
    
#     ## Print final grid ##
#     final_grid=''
#     for i in grid:
#         final_grid += ''.join(i)
#         final_grid += '\n'
    
#     return final_grid 
    

# print(simulate((list_of_xs[0][0]-1, list_of_xs[0][1]), d, grid))
# print(simulate((list_of_xs[0][0]+1, list_of_xs[0][1]), d, grid))
# print(simulate((list_of_xs[0][0], list_of_xs[0][1]+1), d, grid))
# print(simulate((list_of_xs[0][0], list_of_xs[0][1]-1), d, grid))