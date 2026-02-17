
"""
HANDIN 4 (triplet distance - part II)

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution 
    
In most of the problems in this assignment we had to use recursive functions, and we did, 
but knowing how to implement it was quite hard, while futher on correcting for efficiency 
seems very time consuming in itself. We haven't used that much list comprehention, which we 
probably could inlude more places. The only function that uses it is generate_triplet. 
    
"""

from random import randint
from time import time


# last weeks assignment
def generate_labels(x):
    return [f"L{j}" for j in range(x)]
def permute(L):
    newList = []
    while len(newList)<len(L):
        randomNumber = randint(0, len(L)-1)
        if L[randomNumber] not in newList: 
            newList.append(L[randomNumber])
    return newList
def pairs(L):
    return [(j, i) for j in L for i in L if j < i]
def canonical_triplets(x,y):
    return [(j,i) for j in x for i in pairs(y)]
def anchored_triplets(x,y):
    return canonical_triplets(x,y)+canonical_triplets(y,x)
L = permute(generate_labels(6))
Q = permute(generate_labels(6))

# a) Make a recursive function generate_tree(labels), that given a list of labels labels, 
#    returns a random binary tree where the list of leaf labels from left to right in the tree 
#    equals labels.

def generate_tree(list):
    if len(list) == 1:
        return list[0]
    
    Rand_split = randint(1,len(list)-1)
    left_list = list[:Rand_split]
    right_list = list[Rand_split:]
    
    left_tree = generate_tree(left_list)
    right_tree = generate_tree(right_list)
    
    return (left_tree, right_tree)

tree1 = generate_tree(L)

# print(f"Random binary tree of list og labels {L}: {tree1}\n")

# b) Make a recursive function generate_triplets(tree) that returns a pair (labels, triplets) 
#    where labels is a list of all leaf labels of tree, and triplets is a list of all canonical 
#    triplets anchored at some node of tree.

def generate_triplets(tree):
    def find_labels(tuple_string):
        if isinstance(tuple_string, str):
            return [tuple_string]
        elif isinstance(tuple_string,tuple):
            left = find_labels(tuple_string[0])
            print(f"left: {left}")
            right = find_labels(tuple_string[1])
            return [label for label in left]+[label for label in right]
    
    def triplets(trees):
        if  isinstance(trees,tuple):
            outer_triplets = anchored_triplets(find_labels(trees[0]),find_labels(trees[1]))
            inner_triplets = triplets(trees[0]) + triplets(trees[1])
            return outer_triplets + inner_triplets
        return []
    
    return find_labels(tree), triplets(tree)

labels, tree_node = generate_triplets(tree1)

print(f"List of all canonical triplets from the list of labels {labels} acnchored at some node of tree:\n {tree_node}\n")

#   c) Make a function triplet_distance(tree1, tree2) that computes the triplet distance 
#      between the trees tree1 and tree2. The two trees are assumed to have the same set 
#      of labels.

def triplet_distance(x,y):
    labels_x, triplets_x = generate_triplets(x)
    triplets_y = generate_triplets(y)[1]
    n = len(labels_x)
    distance = n*(n-1)*(n-2)/6
    len_x =len(triplets_x)
    len_y =len(triplets_y)
    count = len(set(triplets_x) & set(triplets_y))
    return distance-count 

tree2 = generate_tree(Q)

print(f"The distance betweeen tree1 and tree2: {triplet_distance(tree1,tree2)}\n")

# d) What is the order of the tree sizes you can handle with generate_tree and 
#    triplet_distance in reasonable time - say about 10 seconds? Tens, hundreds, 
#    thousands, millions... of leaves? Use the function generate_tree to generate 
#    random trees of increasing sizes and measure the time for generate_tree and 
#    triplet_distance separately.

print("Time it takes compiling the functions generate_tree and triplet_distence:\n")

for n in range(100,400,30):
    tree1 = permute(generate_labels(n))
    tree2 = permute(generate_labels(n))
    start = time()
    L = generate_tree(tree1)
    Q = generate_tree(tree2)
    triplet_distance(L,Q)
    end = time()
    print(f"For {n} labels : {end-start}s\n")
    if end-start>10:
        break
    
    

