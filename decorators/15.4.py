r'''
Generalize your solution to Exercise 15.3, so that it can handle multiline output.

@BoxIt
def test():
    return 'This\n   is a\n      test'

@BoxIt
@BoxIt
def plus(x, y):
    return f'{x} + {y} = {x + y}'

print(test())
print(plus(3, 4))
should print the following

+------------+
| This       |
|    is a    |
|       test |
+------------+
+---------------+
| +-----------+ |
| | 3 + 4 = 7 | |
| +-----------+ |
+---------------+
'''
def BoxIt(f):
    def wrapper(*args):
        lines = f(*args).split('\n')
        length = max(len(i) for i in lines)
        final_string = f'+{'-'*(length+2)}+'
        for i in range(len(lines)):
            final_string +=f'\n| {lines[i].ljust(length)} |'
        final_string += f'\n+{'-'*(length+2)}+'
        return final_string
    return wrapper

@BoxIt
def test():
    return 'This\n   is a\n      test'

@BoxIt
@BoxIt
def plus(x, y):
    return f'{x} + {y} = {x + y}'

print(test())
print(plus(3, 4))