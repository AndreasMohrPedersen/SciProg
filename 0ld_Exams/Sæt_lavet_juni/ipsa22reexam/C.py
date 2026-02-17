'''
    CAPITALS

    Remove all lower case letters from a string.

    Input:  A single line with a string containtin lower and capital letters,
            and length between 1 and 100.

    Output: The input string with all lower case letters removed.

    Example:

      Input:  ComeLateAndStartSleeping

      Output: CLASS
'''


# insert code

string = input()

new_string = r""
for i in string:
    if i.isupper():
        new_string+=i
    else:
        continue
print(new_string)