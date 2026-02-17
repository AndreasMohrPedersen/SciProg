'''
    COIN COLLECTOR

    Consider a rectangular maze of height x width cells. Each cell is
    either blocked by a wall '#', a free cell '.', a cell with a gold
    coin 'x', or a starting cell 'S'. A maze contains exactly one 'S'.
    Your task is to compute how many gold coins can be collected
    starting from 'S' when you are only allowed to move horizontally or
    vertically to adjacent cells not blocked by a wall. See example below.

    Input:

      The first line contains two positive integers height and width,
      separated by space, where 1 <= height <= 25 and 1 <= width <= 25.
      The following height lines each contain a row of the maze.  Each
      row has length width and contains only characters from '#Sx.'.

    Ouput: 

      A single line with the number of gold coins collectable from 'S'.

    Example:

      Input:  7 9
              #########
              #..x.x.x#
              ###.#####
              #.#S.x#x#
              #.#####.#
              #.#x.x.x#
              #########

      Output: 4
'''
# 15 21
#####################
#...#.#x#.#.#x.x#..x#
#####.###.#.###.#.###
#.#..x.......x#.#x#.#
#.#.#.###########.###
#.#.#.#.#...#...#x#.#
#####.#.#####.#######
#.#.#...#...#x....#.#
###.###.###.#.#.#.###
#..x#.#x#...#x.x.x..#
#.#####.###.#.#####.#
#.....#.......#..x#S#
#####.#.#.###.#######
#..........x#x.x#.#.#
#####################

pass  # insert code here
## recursion ##
# height, width = 7,9
height, width = map(int, input().split())

maze = [list(input()) for _ in range(height)]
# maze =[['#','#','#','#','#','#','#','#','#'],
#         ['#','.','.','x','.','x','.','x','#'],
#         ['#','#','#','.','#','#','#','#','#'],
#         ['#','.','#','S','.','x','#','x','#'],
#         ['#','.','#','#','#','#','#','.','#'],
#         ['#','.','#','x','.','x','.','x','#'],
#         ['#','#','#','#','#','#','#','#','#']]

## function to find the starting point S##
def find_start(maze, symbol):
  for i, row in enumerate(maze):
    for j, col in enumerate(row):
      if col==symbol:
        return (i, j)
start = find_start(maze, 'S')

visited = [[False for _ in range(width)] for _ in range(height)]

count=0
def maze_solver(maze, start):
  global count
  row, col = start
  if visited[row][col] == False and 0<row<=height and 0<col<=width and maze[row][col]!='#':
    if maze[row][col]=='x':
      count+=1
    
    maze[row][col] = '*'
    visited[row][col]=True
    maze_solver(maze, (row+1, col))
    maze_solver(maze, (row-1, col))
    maze_solver(maze, (row, col-1))
    maze_solver(maze, (row, col+1))  

maze_solver(maze, start)
print(count)

## print maze ##
# for i in maze:
#   print(''.join(i))



    
# ## find s ##
# start_position = (0,0)
# for i in range(height):
#   for j in range(width):
#     if maze[i][j]=='S':
#       start_position=(j,i)
  
# repository = []

# def solver(maze, start_position):
#   x,y=start_position
# ##possible moves ##
#   if maze[y][x] != '#':
#     if maze[y][x] == 'x':
#       repository.append('x')
#       maze[y][x] = '#'
#     elif maze[y][x] == '.':
#       maze[y][x] = '#'
#     elif maze[y][x] == 'S':
#         maze[y][x] = '#'
      
#     solver(maze, (x-1,y))
#     solver(maze, (x+1,y))
#     solver(maze, (x,y-1))
#     solver(maze, (x,y+1))
#   # else:
#   #   return

#   # for i in maze:
#   #     print(''.join(i))  
# solver(maze, start_position)

# print(len(repository))
    
