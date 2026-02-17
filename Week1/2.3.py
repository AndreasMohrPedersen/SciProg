a = float(input('endpoint a: '))
b = float(input('endpoint b: '))
c = float(input('endpoint c: '))
d = float(input('endpoint d: '))

#ordering of intervals
int1 = [min(a,b), max(a,b)]
int2 = [min(c,d), max(c,d)]

#check for overlap(4 combinations)
if int1[0]<int2[0] and int1[1]>int2[0] and int1[1]<int2[1]:
    print(str(int1)+" and "+ str(int2)+ " overlap in the interval "+ str([int2[0],int1[1]]))
elif int1[0]<int2[1] and int1[1]>int2[1] and int1[0]>int2[0]:
    print(str(int1)+" and "+str(int2)+ " overlap in the interval " + str([int1[0],int2[1]]))
elif int1[0]<int2[0] and int1[1]>int2[1]:
    print(str(int1)+ " and "+ str(int2)+ " overlap in the interval " + str(int2))
elif int1[0]>int2[0] and int1[1]<int2[1]:
    print(str(int1)+ " and "+ str(int2)+ " overlap in the interval "+str(int1))
else:
    print(str(int1)+" and "+ str(int2)+ " do not overlap")