'''
    RESTRICT

    Create a function restrict(dictionary, keys) that takes a dictionary
    and a list of keys as arguments, and returns a new dictionary with
    all (key, value) items from the input dictionary where the key is
    also in keys.

    Input:  A single line with a Python expression using the function
            restrict.  The argument dictionary contains at most 100
            items and keys at most 100 keys.

    Output: The result of evaluating the input expression.  The items
            in the returned dictionary should be inserted in the same
            order as in the input dictionary.

    Example:

      Input:  restrict({'a': 1, 'b': 2, 'c': 3}, ['b', 'a', 'd'])

      Output: {'a': 1, 'b': 2}

    Note: The below code already reads and evaluates the input.
'''


def restrict(dictionary, keys):
    keys_in_dict = dictionary.items()
    new_dict = {}
    for key, value in keys_in_dict:
      if key in keys:
        new_dict.update({key:value})    
    return new_dict 
    # insert code
    

# print(restrict({'a': 1, 'b': 2, 'c': 3}, ['b', 'a', 'd']))

print(eval(input()))
