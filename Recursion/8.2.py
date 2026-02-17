def permutations(L):
    ## base case ##
    if len(L)==0:
        return [L[:]] ## valid for instances of elements in L(that is str,tuple,...)
    else:
        P=permutations(L[1:]) ## 1st element sliced
        return [p[i:]+L[:1]+p[:i] for p in P for i in range(len(L))]
# print(permutations(['a','b','c']))

def subsets(L):
    if len(L)==0:
        return [L[:]]
    else:
        a = subsets(L[1:])
        print(a)
        return a+[L[:1] + b for b in a]
print(subsets([1,2]))