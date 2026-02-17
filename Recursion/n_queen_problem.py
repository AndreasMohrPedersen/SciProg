class Solution:
    def solve(n: int):
        col = set()
        posDiag = set()#(r+c)
        negDiag = set()#(r-c)
        
        board = [['.']*n for _ in range(n)]
        res = []
        
        def recursion(r): #(r,c)=(i,j)
            if r==n:
                copy = [''.join(row) for row in board]
                res.append(copy)
                return
        
            for c in range(n):
                if c in col or (r+c) in posDiag or (r-c) in negDiag:
                    continue
                col.add(c)
                posDiag.add((r+c))
                negDiag.add((r-c))
                board[r][c]='Q'
                
                recursion(r+1)
                
                col.remove(c)
                posDiag.remove((r+c))
                negDiag.remove((r-c))
                board[r][c]='.'
        recursion(0)
        return res

p = Solution

for solution in p.solve(n=8):
    print('\nnew solution: \n')
    for row in solution:
        print(row)
    
    