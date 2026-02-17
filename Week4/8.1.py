"""
Make a recursive function cases(s) that given a string s, generates a list of all 
possible upper and lower case combinations of the letters in the string. E.g. 
cases('abcB') should return a list containing the following 16 strings ['abCb', 
'abCB', 'abcb', 'abcB', 'aBCb', 'aBCB', 'aBcb', 'aBcB', 'AbCb', 'AbCB', 'Abcb', 
'AbcB', 'ABCb', 'ABCB', 'ABcb', 'ABcB'], not necessarily in this order.

Hint. Use .lower() and .upper() to convert a string containing one letter to lower 
and upper case.
"""
str = 'ab'

def cases(s):
    if len(s) == 1:
        return [s.lower(), s.upper()]
    return [f"{j}{i}" for j in cases(s[0]) for i in cases(s[1:])]
    
print(cases(str))          
""" ex. lecture
def recursive_function(x):
    if x>0:
        print("start", x)
        recursive_function(x - 1)
        print("end", x)
    else:
        print("done")
print(recursive_function(2))"""
        