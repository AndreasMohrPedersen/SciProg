
input_maze= ["#######A###########",
            "#.......#.#...#...#",
            "#.###.###...#.#.#.#",
            "#...#.....#.#...#.#",
            "#.#.###.#.#.#.###.#",
            "#.#.....#...#.#...#",
            "#.###########.#.#.#",
            "#.#.#.....#...#.#.#",
            "#.#.#####.#####.#.#",
            "#.........#.....#.#",
            "###############B###"]


def explore(i, j):
    global solution, visited
    if (0 <= i < n and 0 <= j < m and
        maze[i][j] != '#' and not visited[i][j]):
        visited[i][j] = True
        if maze[i][j] == 'B':
            solution = True
        explore(i - 1, j)
        explore(i + 1, j)
        explore(i, j - 1)
        explore(i, j + 1)

def find(symbol):
    for i, row in enumerate(maze):
        j = row.find(symbol)
        if j >= 0:
            return (i, j)   

n, m = 11, 19
# [int(x) for x in input().split()]
# maze = [input_maze for i in range(n)]
maze = [i for i in input_maze]
solution = False
visited = [m * [False] for i in range(n)]
explore(*find('A'))
if solution:
    print('path from A to B exists')
else:
    print('no path')
    
print('\n'.join(maze))
# for i in visited:
#     print((str(i)))
