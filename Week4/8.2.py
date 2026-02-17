"""Make a recursive function subsets(L) that given a 
list L returns a list of all subsets of L (each subset being a list). 
E.g. subsets([1, 2]) should return [[], [1], [2], [1, 2]]. The order 
of the returned lists can be arbitrary."""

List=[1,2]

def subsets(L):
    if L == []:
        return [[]]

    x = subsets(L[1:])
    return x + [[L[0]] + y for y in x]
print(subsets(List))

        