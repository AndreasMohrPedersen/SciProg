a = [[1, 2], [3, 4]]
b = a
c = a[:]
b[0] = [5, 6]
c[1][1] = 7
print(a, b, c)

'''
The first line defines a list a containg two elements which are also lists.
The second and third line sets b and c equal to list a.
The fourth line sets the second entrance in b equal til [5,6].
The fith line set the second element in the second entrance of c equal to 7. 
'''