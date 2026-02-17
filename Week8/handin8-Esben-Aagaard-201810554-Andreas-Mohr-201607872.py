"""
HANDIN 8 - longest common subsequence

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution:
    For the most part the implementation of the algoritm was straight forward following the 
    suggestions in the exercise description. However one concern is handling strings containing
    two unique substring of equal length as is the case for strings 'abca' and 'acba'.
    In this case we were unable to make the function return both substrings. Propably the issue 
    is the recursive nature of the function which make it difficult to call the different branches
    simultaneaously.  
"""
# memoize
def memoize(f):
    # answers[args] = f(*args)
    answers = {}
    def wrapper(*args):
        if args not in answers:
            answers[args] = f(*args)
        return answers[args]
    return wrapper

#test strings
x = 'abca'
y = 'acba'

#### a) ####
@memoize
def lcs_length(x,y):
    if x=='' or y=='':
        return 0 
    
    if x[-1] == y[-1]:
        return 1 + lcs_length(x[:-1], y[:-1])
    
    return max(lcs_length(x[:-1], y), lcs_length(x, y[:-1]))
    
length_of_lcs = lcs_length(x,y)
print(length_of_lcs)

#### b) ####
@memoize
def lcs(x,y):
    if x=='' or y=='':
        return ""
    
    if x[-1] == y[-1]:
        return lcs(x[:-1], y[:-1]) + x[-1]

    if lcs_length(x[:-1], y)>=lcs_length(x, y[:-1]):
        return lcs(x[:-1], y)
    
    if lcs_length(x[:-1], y)<lcs_length(x, y[:-1]):
        return lcs(x, y[:-1])    

LCS = lcs(x,y)
print(LCS)