
class SolutionFound(Exception):#user defined exception
    pass

def subset(x, L):
    if L == []:
        # print(None)
        return [[]]
    else:
        a = subset(x,L[1:])
        sub = []
        for b in a:
            sub.append([L[0]]+b)
            if sum([L[0]]+b)==x:
                print([L[0]]+b)
                raise SolutionFound
        return a + sub
        # return a + [[input[0]] + b for b in a]

try:
    fullList = [2, 3, 8, 11, -1]
    theSubSets = subset(19, fullList)
except SolutionFound:
    print('solution')
    
# print(subset_sum(12, [2, 3, 8, 11, -1]))
# [2, 11, -1]