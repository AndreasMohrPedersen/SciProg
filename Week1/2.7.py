import math

n = float(input('n: '))
x0 = n
i=0

def f(x):
    return x**2-n
def df(x):
    return (2*x)
    
while  i < 10000:
    x0 = x0 - f(x0)/df(x0)
    if abs(f(x0)) <0.001:
        print(x0)
        break
    i += 1
    
print(math.sqrt(n))