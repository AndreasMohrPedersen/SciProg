r'''
Make a generator version of the subsets function (see Exercise 8.2) using the yield keyword.
'''
# def subsets(L):
#     if len(L)==0:
#         return [L[:]]
#     else:
#         a = subsets(L[1:])
#         print(a)
#         return a+[L[:1] + b for b in a]

def subsets_generator(L):
    if len(L) == 0:
        yield L[:]
    else: 
        a=subsets_generator(L[:-1])   
        for item in a: 
            yield item + [L[-1]]##add the last element
            yield item ##discard it 
        
# print(list(subsets([1,2])))
# print(next(subsets([1,2])))
for value in subsets_generator([1]):
    print(f"{value}")