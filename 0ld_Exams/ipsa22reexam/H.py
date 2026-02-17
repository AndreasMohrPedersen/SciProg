r'''
    NO UNARY

    Consider trees represented by recursive tuples, where all leaves
    are strings and internal nodes are tuples.  Below are two examples
    of such trees, where * denotes a tuple.  Your task is to implement
    a function remove_unary(tree) that removes all unary internal
    nodes from a tree by replacing a node with a single child by the
    single child.

     ((('A', 'B'),), 'C', ('D',))   (('A', 'B'), 'C', 'D')

                *                             *
               /|\                           /|\ 
              / | \                         / | \
             /  |  \     remove_unary      /  |  \
            *  'C'  *      ------->       *  'C' 'D'
            |       |                    / \
            *      'D'                 'A' 'B'
           / \
         'A' 'B'

    Input:  A Python expression using the function remove_unary.
            It is guaranteed that all tuples in the representation
            of a tree contain at least one element.

    Output: The result of evaluating the input expression.

    Example:

      Input:  remove_unary(((('A', 'B'),), 'C', ('D',)))

      Output: (('A', 'B'), 'C', 'D')

    Note: The below code already handles reading the input and
          printing the output of evaluating the expression.
'''
## len((('A', 'B'),))==1
def remove_unary(tree):
    ## base case ##
    if isinstance(tree, str):
        return tree
    if isinstance(tree,tuple):
        if len(tree)==1:
            return remove_unary(tree[0])
    # print(tree)
    return tuple(remove_unary(child) for child in tree)

# print(remove_unary(((('A', 'B'),), 'C', ('D',))))



# def remove_unary(tree):
#     # insert code
#     pass
#     if isinstance(tree, str):
#         return tree
#     if len(tree)==1:
#         return remove_unary(tree[0])
    
#     return tuple(remove_unary(child) for child in tree)
## process ##
# 1.: start by acessing what happens for different instances of tree
#       - if instance is a str then we just wish to return the str 
#       - to remove excess parenthesis we check the length of the tuple, if == 1 we call the function on the first element of the tuple 
#         this requirement is met for tuples on form (('a'),)
#       - we now want to return a tuple calling our function for each element in the input tuple(often smart to use list comprehension)

print(eval(input()))

# print(remove_unary(((('A', 'B'),), 'C', ('D',))))

# print(len((('A', 'B'),)))