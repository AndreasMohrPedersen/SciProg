r'''
Create a decorator @BoxIt for functions returning a string. The output of a function returning a string should be converted into a new string, with the output put into a 'box' (see example below). You can assume that the string returned by a function only consist of a single line of text, i.e. the string does not contain '\n'.

@BoxIt
def plus(x, y):
    return f'The sum of {x} and {y} is {x + y}'

print(plus(3,4))
should print the following

---------------------------
| The sum of 3 and 4 is 7 |
---------------------------
'''
def BoxIt(f):
    def wrapper(*args):
        length = len(f(*args))
        return f'{'-'*(length+4)}\n| {f(*args)} |\n{'-'*(length+4)}'
    return wrapper

@BoxIt
def plus(x, y):
    return f'The sum of {x} and {y} is {x + y}'

print(plus(3,4))