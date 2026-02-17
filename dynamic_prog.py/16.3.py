def memoize(f):
    # answers[args] = f(*args)
    answers = {}
    def wrapper(*args):
        if args not in answers:
            answers[args] = f(*args)
        return answers[args]
    return wrapper
## for test ##
x = 'abca'
y = 'acba'

## a ##
@memoize
def lcs_length(x_len, y_len):
    if x_len==0 or y_len==0:
        return 0
    if x[x_len-1]==y[y_len-1]:
        return 1+lcs_length(x_len-1, y_len-1)
    return max(lcs_length(x_len, y_len-1), lcs_length(x_len-1, y_len))

print(lcs_length(len(x), len(y)))

## b ##
def lcs(x, y):
    if x=='' or y=='':
        return ''
    if x[-1]==y[-1]:
        return lcs(x[:-1], y[:-1])+x[-1]
    return lcs(x[:-1], y ) or lcs(x, y[:-1])

print(lcs(x, y))