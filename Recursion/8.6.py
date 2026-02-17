tree =((('a', 'b'), 'c'), ((('d', 'e'), 'f'), 'g'))
leaves = {'a', 'c', 'd', 'f', 'g'}

def extract(tree, leaves):
    def modify_tree(tree, leaves):    
        if isinstance(tree, str):
            if tree in leaves:
                return tree
            else:
                return
        return tuple(modify_tree(child, leaves) for child in tree)
    
    none_tree = modify_tree(tree, leaves)
    
    def remove(none_tree):
        if isinstance(none_tree, str):
            return none_tree
        if None in none_tree:
                return remove(none_tree[0]) if none_tree[0] != None else remove(none_tree[1])
        return tuple(remove(child) for child in none_tree)
    return remove(none_tree)
    
print(extract(tree, leaves))
# print(len(('a','')))