"""
HANDIN 3 (leaves and stuff)

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution 
    One could argue that we could make a different text in the input, but we    didn't expect for it to be that important.
    We could also instead try to make tabular representation, such that it was more visuable for loans payed off during years. 
    The output of the program is constructed as a string which is appended with the value of the loan throughout the loop. 
    The assignment could also have been solved in other ways aswell. Instead 0ne could be to make a empty list [], and use the append() 
    method to add the values of the loan to the list through the loop.
    
"""

from random import randint

# a. Make a function generate_labels(n), that given an integer n returns a list of n distinct strings, e.g. 'A', 'B', ... or 'L1', 'L2' ...

x = 3 # number of distinct strings


def generate_labels(x):
    return [f"L{j}" for j in range(x)]


print(f"\nString of distinct komponents: {generate_labels(x)}")


L = generate_labels(x)


# b. Make a function permute(L), that given a list L, returns a new list containing a random permutation of the elements in L.


def permute(x):
    newList = []
    while len(newList)<len(x):
        randomNumber = randint(0, len(x)-1)
        if x[randomNumber] not in newList: 
            newList.append(x[randomNumber])
    return newList

print(f"\nA random permutation of this string: {permute(L)}")


# c. Make a function pairs(L), that given a list of comparable elements, returns a list of all pairs, i.e. tuples with two elements, (a, b) where a < b.

def pairs(x):
    return [(j, i) for j in x for i in x if j < i]


print(f"\nAll pairs distict pairs in this string: {pairs(L)}")

# d. Make a function canonical_triplets(A, B) that returns a list of all canonical triples where the left subtree contains a label from A and the right subtree is a pair from B.

L1 = ["L1","L2"]
L2 = ["L3","L4","L5"]

def canonical_triplets(x,y):
    return [(j,i) for j in x for i in pairs(y)]

print(f"\nFrom the list {L1}, and pars from {L2}, we would have the following priplets: {canonical_triplets(L1,L2)} ")

# e. Make a function anchored_triplets(L, R) that returns a list of all canonical triples anchored at a node v where the leaves in the left subtree of v contains the labels in the list L and the leaves in the right subtree of v contains the labels in the list R.

L1 = ["A", "F", "B"]
L2 = ["C", "D", "E"]

def anchored_triplets(x,y):
    return canonical_triplets(x,y)+canonical_triplets(y,x)


print(f"\nFrom the lists {L1} and {L2} we would have the following priplets: {anchored_triplets(L1,L2)} ")
