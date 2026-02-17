r'''
11 19
#######A###########
#.......#.#...#...#
#.###.###...#.#.#.#
#...#.....#.#...#.#
#.#.###.#.#.#.###.#
#.#.....#...#.#...#
#.###########.#.#.#
#.#.#.....#...#.#.#
#.#.#####.#####.#.#
#.........#.....#.#
###############B###
'''
y, x = map(int, input().split())
maze = [list(input()) for i in range(y)]

def find_start(maze, symbol):
    for y, row in enumerate(maze):
        for x, column in enumerate(row):
            if column==symbol:
                return (y,x)
start = find_start(maze, 'A')
# print(start)

solution_exists = False
visited = [[False for _ in range(x)] for _ in range(y)]

def explore(maze, start):
    global solution_exists, visited
    i,j = start
    if 0<=i<y and 0<=j<x and maze[i][j]!='#' and visited[i][j]==False:
        if maze[i][j]=='B':
            solution_exists = True

        maze[i][j]='x'
        visited[i][j] = True ##sets spot equal to # when tried such that we do not test the same paths multiple times
        # if solution_exists==False:
      
        explore(maze, (i+1,j))#up
        explore(maze, (i-1,j))#down
        explore(maze, (i,j+1))#right
        explore(maze, (i,j-1))#left
            
    return maze
    # for line in maze:
    #     print(''.join(line))

sol = explore(maze, start)
for line in sol:
    print(''.join(line))
print(f'solution_exists: {solution_exists}')