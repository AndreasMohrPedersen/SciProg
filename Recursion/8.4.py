tree = ('a', ('b', 'c'))
dict = {'a': 'x', 'c': 'y'}

def relabel(tree, dict):
    if isinstance(tree, str) and tree in dict.keys():
        return dict.get(tree)
    elif isinstance(tree, str) and tree not in dict.keys():    
        return tree
    
    return tuple(relabel(child, dict) for child in tree)
        
print(relabel(tree, dict))
# print(dict.keys())
# print(dict.get('a'))