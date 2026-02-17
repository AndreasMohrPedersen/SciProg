
try:
    two_ints = input('input two integers, seperated by blank:')
    sum = 0
    for i in range(len(two_ints.split())):
        sum += int(two_ints.split()[i])
    print(sum)
except ValueError:
     print('invalid input')