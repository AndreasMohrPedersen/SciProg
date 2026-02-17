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
pass
read_string = input()
upper_case_string = ''
for letter in read_string:
        if letter.isupper():
                upper_case_string+=letter
print(upper_case_string)