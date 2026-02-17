from random import randint

lengthList = 4

L = []

for i in range(0,lengthList):
    a = randint(0,100)
    b = randint(0, 100)
    L.append([min(a, b), max(a,b)])

L_sorted = sorted(L)
print('Sorted list: '+str(L_sorted))
L_sorted.append([101,101])

# computes a new list L_ of disjoint intervals but with identical union
L_ = []
i = 0

while i < lengthList-1:
    for j in range(i+1, lengthList): # could be done using while j<=lengthList or L_sorted[i][1] > L_sorted[j][0]:would need to set #j=i+1
        if  L_sorted[i][1] < L_sorted[j][0]:
            break
        L_sorted[i][1] = max(L_sorted[i][1], L_sorted[j][1])#else statement could be included, but is not needed due to the break statement
    L_.append(L_sorted[i])
    i=j

print('Disjoint list: '+str(L_))


#double loop solution
# i=0
# while i<lengthList:
#     j=i+1
#     while L_sorted[i][1]>L_sorted[j][0]:
#         L_sorted[i][1] = max(L_sorted[i][1], L_sorted[j][1])#does 
#         j += 1
#     L_.append(L_sorted[i])
#     i=j