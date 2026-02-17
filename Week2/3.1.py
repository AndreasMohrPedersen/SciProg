from math import pi
# print('A string: "%s"' % 'Hello World')#%s is a placeholder for statment after % 
# print('An integer: %s' % 27) #with integer
# print('A float: %s' % 27.0) #with float
# print('A float: %s' % pi)
# print('A float: %s' % pi * 2) #assigns statement to placeholder twice  
# print('A float: %s' % (pi * 2)) #assigns 2pi to place
# print('A float: %.2f' % pi)#f=floats, states number of decimals after .
# print('A float: [%5.2f]' % pi)#number of places in statement.number of decimals
# print('A float: [%+6.2f]' % pi)
# print('A float: [%+.2f]' % pi)
# print('A float: [%08.2f]' % pi)#fills empty spaces assgined by 8 with 0's
# print('An integer: [%08d]' % 42)#d = numbers

#Statement written using f-strings
string = 'hello world'
print(f'A string: {string!r}')
print(f'An integer: {27}')
print(f'A float: {27.0}')
print(f'A float: {pi }')
print(f'A float: {pi } '*2)
print(f'A float: {pi*2}')
print(f'A float: {pi:.2f}')
print(f'A float: {pi:{5}.{3}}')# {value:{width}.{precision}}
print(f'A float: {pi:.2f}')
print(f'A float: {pi:+6.2f}')
print(f'A float: {pi:+.2f}')
print(f'A float: {pi:08.2f}')
print(f'An integer: {42:08d}')