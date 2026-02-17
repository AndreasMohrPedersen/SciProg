"""Implement your own version my_zip of zip, such that 
my_zip([L1, L2,..., Lk]) == list(zip(L1, L2, ...., Lk))."""
first = sorted(['Donald', 'Mickey', 'Scrooge'])
last = sorted(['Duck', 'Mouse', 'McDuck'])


def my_zip(*L): #*arg allows for a variable number of arguments in func(can also use **kwargs keyword argument)
    return list(zip(L))

print(my_zip(last, first))