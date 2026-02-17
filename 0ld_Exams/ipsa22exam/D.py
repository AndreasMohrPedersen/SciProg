'''
    PLUSMINUS

    Write a function plusminus(x1, x2, x3, ..., xk) that can take zero
    or more integer arguments and returns x1 - x2 + x3 - x4 + x5 - ...
    E.g. plusminus(10, 5, 6, 2) = 10 - 5 + 6 - 2 = 9.

    Input:  A Python expression using the function plusminus.

    Output: The result of evaluating the expression.

    Example:

      Input:  plusminus(10, 5, 6, 2)

      Output: 9

    Note: The below code already handles reading the input.
'''


# insert code
def plusminus(*args):
    list_of_args = [arg for arg in args]
    total_sum = 0
    for i in range(len(list_of_args)):
        if i % 2==0:
          total_sum+=list_of_args[i]
        else:
          total_sum-=list_of_args[i]
    return total_sum
print(eval(input()))
