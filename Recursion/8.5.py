
def add_leaves(tree, leaves=None):
    if leaves == None:
        leaves = set()
    if isinstance(tree, str):
        leaves.add(tree)
    else:
        for child in tree:
            add_leaves(child, leaves)
    return leaves


tree = ((('A', 'B'), 'C'), ('D', ('F', 'E')))

## function needs to carry thorugh the list in order not to overwrite it, hence the second input##
def valid_binary_tree(tree, list_of_strings=None):
    if list_of_strings==None:
        list_of_strings = []
    if isinstance(tree,str):
        list_of_strings.append(tree)
    else:
        for child in tree:
            valid_binary_tree(child, list_of_strings)    
    if len(list_of_strings)==len(set(list_of_strings)):
        return True
    return False

print(valid_binary_tree(tree))