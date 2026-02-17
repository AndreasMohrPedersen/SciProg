import random
import time

#test = [3, 2, 3, 1, 2, 3, 1]
rand_list=[]#random list of length n
n=10000
for i in range(n):
    rand_list.append(random.randint(1,1000))

def identical_pairs(L):
    start = time.time()
    sortedList = sorted(L)
    count = 0
    for i in range(len(sortedList)-1):
        j=i+1
        while j>i and j<len(sortedList) and sortedList[i]==sortedList[j]:#only searches while 
            count += 1
            j += 1
    elapsedTime = time.time()-start
    return count, elapsedTime

print(identical_pairs(rand_list))
