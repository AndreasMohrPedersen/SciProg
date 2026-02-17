x = int(input('Choose x:'))
i = 2

primefactors = []
while i <= x:
    if x % i == 0:
        primefactors.append(i)
        x /= i #sets x to x/i
    else: 
        i += 1   
        
print(primefactors)