x = int(input('x: ')) #takes an input x

#starting conditions
low = 0
high = x + 1

'''while True:  # low <= sqrt(x) < high:
#    print("low: "+str(low))
    if low + 1 == high:
        break

    mid = (high + low) // 2

    if mid * mid <= x:
        low = mid
        #print("low: "+str(low))
        continue

    high = mid
#    print("mid: "+str(mid))
#    print("low: "+str(low))
#    print("high: "+ str(high))
print(low)  # low = floor(sqrt(x))'''

while low + 1 < high:
    mid = (high + low) // 2

    if mid * mid <= x:
        low = mid
    else:
        high = mid
        
print(low)  # low = floor(sqrt(x))
