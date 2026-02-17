r'''Create a function decorator @enforce_integer_return that checks if a function returns a value of type int and raises an AssertionError if the result is of a different type. The decorator could e.g. be used as in the example below.

> @enforce_integer_return
  def my_sum(x, y):
      return x + y

> my_sum(19, 23)
42

> my_sum(1, 2.5)
...
AssertionError: result must be int
'''

def enforce_integer_return(f):
    def wrapper(*args):
        assert all([isinstance(x, int) for x in args]),\
            'all arguments most be int'
        return f(*args)
    return wrapper

@enforce_integer_return
def my_sum(x, y):
    return x + y

print(my_sum(1, 2.5))
# print(my_sum(19, 23))