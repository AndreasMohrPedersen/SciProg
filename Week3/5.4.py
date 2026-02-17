"""Make a method flatten(L) that given a list of lists L = [L1,L2,...,Lk] returns 
one list that is the concatenation of all lists, i.e. L1 + L2 + ··· + Lk. 
Your implementation should use list comprehension."""
l1 = [1,2,3,4]
l2 = [5,6,7,8]
l3 = [7,6,5,4]
List = [l1, l2, l3]

def flatten(L):
    comprehendedList = [j for i in L for j in i]# [(j for i in L) for j in i] comprehended list inside comprhented list
    return comprehendedList

print(flatten(List))