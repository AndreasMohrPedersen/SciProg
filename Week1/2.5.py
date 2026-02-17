x = int(input('x: '))
i = 2

while i<x and x>=2:
    divide = x % i
    if divide == 0:
        print('x is not a prime, divisble by ' + str(i)) #only finds the first divisible factor, there may be more
        break        
#    else:
#        print('divsor: ' + str(i) + ' Division/factor: '+ str(divide))
    i += 1
if i == x:
      print('x is a prime')