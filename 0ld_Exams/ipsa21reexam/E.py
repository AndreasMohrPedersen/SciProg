'''
    CAPITALIZE

    Your task is to write a function capitalize(text, skip), that
    capitalizes the first letter in all words in text, except
    for the words contained in the set of words skip. The first
    word should always be capitalized. If skip is omitted from the
    function call, all words should be capitalized.

    Input:  A Python expression using the capitalize function.
            The text argument will only consist of words containing
            lower case letters, separated by spaces.            

    Output: The result of evaluating the input expression.

    Example:

       Input:  capitalize('this is a test', skip={'a', 'is'})

       Output: This is a Test

    Note: The below code already handles input and output.
'''


# insert code
def capitalize(text, skip=[]):
    words = text.split()
    
    new_words = [word.capitalize() if word not in skip else word for word in words]
    new_words[0]=new_words[0].capitalize()
    
    return ' '.join(new_words)

# print(capitalize('a this is a test', skip={'a', 'is'}))
print(eval(input()))
