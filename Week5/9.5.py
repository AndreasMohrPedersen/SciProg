
##### a) #####
def valid(r1, c1, r2, c2): # checks if queen position is valid. 
    if r1 == r2:
        return False
    if c1 == c2:
        return False
    if abs(r1-r2) == abs(c1-c2):
        return False
    return True

n = 8

def find_solution(board_size):
    solution = []
    solution_list = []

    def solve(solution):
        if len(solution) == board_size:
            solution_list.append(solution) #appends solution_list if solutions = to the length of the boardsize
            
        r2 = len(solution)
        
        for c2 in range(board_size):
            is_r2_c2_valid = True
            for r1, c1 in enumerate(solution):
                is_r2_c2_valid *= valid(r1, c1, r2, c2)
                
            if is_r2_c2_valid:
                solve(solution+[c2])

    solve([])
    if len(solution_list)==0:
        solution_list = "no solution"
    return solution_list

def print_solution(solution):
    n= max(solution)
    for x0 in solution:
        print("."*x0 +"Q"+"."*(n-x0))

sols = find_solution(n)
print(len(sols))
if isinstance(sols, str):
    print(sols)
else:
    for i in sols:
        print_solution(i)
        print()