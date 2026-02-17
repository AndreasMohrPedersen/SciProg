r'''
    FLIPPER

    Your task is to mark the trace of a ball on a rectangular board,
    where the ball can bounce off diagonal walls. 

    The ball is initially moving in one of the four directions:
    up = '^', down = 'v', left = '<' or right = '>'. On the board there
    are a set of diagonal walls marked '\' and '/', where the ball will
    change direction. E.g. when the ball is moving '>' (right) and hits '\'
    it will change direction to 'v' (down). See example below. The ball
    will eventually leave the board or enter an infinite cycle.

    Input:  The first line contains two integers rows and columns,
            separated by space, where 1 <= rows <= 25 and 1 <= columns <= 25.
            The following rows lines contains columns symbols, from '.\/<>^v'.
            There will be exactly one symbol from '<>^v' in total, being
            the start position and direction of the ball. '.' are free cells.
            No two wall symbols from '\/' will be adjacent.

    Output: The trace of the ball, i.e. the last rows lines from the input,
            except that all free cells visited by the ball should
            be marked '*', including the starting position.

    Example:

      Input:  10 20
              ....................
              ....................
              .......>........\...
              ....................
              ....................
              ....................
              ....................
              ....................
              ................/...
              ....................
    
      Output: ....................
              ....................
              .......*********\...
              ................*...
              ................*...
              ................*...
              ................*...
              ................*...
              ****************/...
              ....................
'''


# insert code
pass

height, width = map(int, input().split())
board = [list(input()) for _ in range(height)]

# height, width = 10, 10
# board = (['./.......\\',
#         '..../..\..',
#         '..........',
#         '..........',
#         './...../.<',
#         '..........',
#         '..........',
#         '....\..../',
#         '.\...../..',
#         '..........'])
# board= [list(row) for row in board]

up, down, left, right = '^', 'v', '<', '>'

def find_start(board):
    for i, row in enumerate(board):
        for j, col in enumerate(row):
            if col==up or col==down or col == left or col == right:
                return (i, j)
start = find_start(board)

def solver(board, start):
    y, x = start
    if 0<=y<=height and 0<=x<=width:
        if board[y][x]==right:
            board[y][x]='*'
            if x+1<width:
                if board[y][x+1]=='.' or board[y][x+1]=='*':
                    board[y][x+1]=right
                    solver(board, (y, x+1))
                elif board[y][x+1]=='\\':
                    board[y+1][x+1]=down
                    solver(board, (y+1, x+1))
                elif board[y][x+1]=='/':
                    board[y-1][x+1]=up
                    solver(board, (y-1, x+1))
            else:
                return
                
        if board[y][x]==left:
            board[y][x]='*'
            if x-1>=0:
                if board[y][x-1]=='.' or board[y][x-1]=='*':
                    board[y][x-1]=left
                    solver(board, (y, x-1))
                elif board[y][x-1]=='\\':
                    board[y-1][x-1]=up
                    solver(board, (y-1, x-1))
                elif board[y][x-1]=='/':
                    board[y+1][x-1]=down
                    solver(board, (y+1, x-1))
            else:
                return
                
        if board[y][x]==up:
            board[y][x]='*'
            if y-1>=0:
                if board[y-1][x]=='.' or board[y-1][x]=='*':
                    board[y-1][x]=up
                    solver(board, (y-1, x))
                elif board[y-1][x]=='\\':
                    board[y-1][x-1]=left
                    solver(board, (y-1, x-1))
                elif board[y-1][x]=='/':
                    board[y-1][x+1]=right
                    solver(board, (y-1, x+1))
            else:
                return
                
        if board[y][x]==down:
            board[y][x]='*'
            if y+1 < height:
                if board[y+1][x]=='.' or board[y+1][x]=='*':
                    board[y+1][x]=down
                    solver(board, (y+1, x))
                elif board[y+1][x]=='\\':
                    board[y+1][x+1]=right
                    solver(board, (y+1, x+1))
                elif board[y+1][x]=='/':
                    board[y+1][x-1]=left
                    solver(board, (y+1, x-1))
            else: 
                return
    final_board=''
    for i in board:
        final_board += ''.join(i)
        final_board += '\n'
        # print(''.join(i))
    return final_board
    
print(solver(board,start))


# ## find start ##
# init_position = 0
# for i in range(len(board)):
#     for j in range(len(board[i])):
#             if board[i][j]==up or board[i][j]==down or board[i][j]==left or board[i][j]==right :
#                 init_position = (i, j)



# def solver(board, init_position):
#     up, down, left, right = '^', 'v', '<', '>'
#     y, x = init_position

#     if board[y][x] == right:
#         board[y][x]='*'
#         if x+1==len(board[y]): #edge of board
#             return
        
#         elif board[y][x+1]=='.' or board[y][x+1]=='*':
#             board[y][x+1]=right
#             solver(board, (y, x+1)) 
            
#         elif board[y][x+1]=='\\':
#             board[y+1][x+1]=down
#             solver(board, (y+1, x+1))
        
#         elif board[y][x+1]=='/':
#             board[y-1][x+1]=up
#             solver(board, (y-1, x+1))
            
#     if board[y][x] == left:
#         board[y][x]='*'
#         if x-1==-1:
#             return
#         elif board[y][x-1]=='.' or board[y][x-1]=='*':
#             board[y][x-1]=left
#             solver(board, (y, x-1)) 
            
#         elif board[y][x-1]=='\\':
#             board[y-1][x-1]=up
#             solver(board, (y-1, x-1))
        
#         elif board[y][x-1]=='/':
#             board[y+1][x-1]=down
#             solver(board, (y+1, x-1))   
        
#     if board[y][x] == up:
#         board[y][x]='*'
#         if y-1==-1:
#             return
        
#         elif board[y-1][x]=='.' or board[y-1][x]=='*':
#             board[y-1][x]=up
#             solver(board, (y-1, x))
            
#         elif board[y-1][x]=='\\':
#             board[y-1][x-1]=left
#             solver(board, (y-1, x-1))
        
#         elif board[y-1][x]=='/':
#             board[y-1][x+1]=right
#             solver(board, (y-1, x+1))
            
#     if board[y][x] == down:
#         board[y][x]='*'
#         if y+1==len(board):
#             return
        
#         elif board[y+1][x]=='.' or board[y+1][x]=='*':
#             board[y+1][x]=down
#             solver(board, (y+1, x))
            
#         elif board[y+1][x]=='\\':
#             board[y+1][x+1]=right
#             solver(board, (y+1, x+1))
        
#         elif board[y+1][x]=='/':
#             board[y+1][x-1]=left
#             solver(board, (y+1, x-1))
    
#     ##return board##
#     final_board=''
#     for i in board:
#         final_board += ''.join(i)
#         final_board += '\n'
#         # print(''.join(i))
        
#     return final_board
    
        
    
            
        
# print(solver(board,init_position))
