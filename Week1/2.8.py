import math

n = float(input("x:"))

def S(n):
    return ((2*math.pi*n)**(0.5)*(n/math.e)**n)

i = 1
factorial = n

while i < n:
    factorial *= (n-i)
    i += 1
print('ratio: '+str(factorial/S(n)))
print('S(n): '+str(S(n)))
print('n!: '+str(factorial))