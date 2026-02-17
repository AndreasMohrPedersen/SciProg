r'''
Create a function decorator @integer_round that can be applied to a function returning a float. The decorated function should apply the builtin function round to the returned float value.

An example using the decorator is

@integer_round
def f(x):
    return x ** 0.5  # square root
where f(30) should return 5, and f(31) should return 6.
'''
def integer_round(f):
    def wrapper(x):
        return round(f(x))
    return wrapper 
    
@integer_round
def f(x):
    return x ** 0.5  # square root

print(f(30), f(31))