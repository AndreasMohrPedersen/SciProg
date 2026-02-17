
def cases(s):
    # base case ##
    if len(s)==1:
        return [s.upper(), s.lower()]
    else:
        
        return [f'{i}{j}' for i in cases(s[:1]) for j in cases(s[1:])]


def cases(s):
    # base case ##
    if len(s)==0:
        return ''#[s.upper(), s.lower()]  
    result=[]
    # two cases
    for string in cases(s[1:]):
        result.append(s[:1].upper()+string)
    # for string in cases(s[1:]):
        result.append(s[:1].lower()+string )
st = 'ab'
print(cases(st))    
    