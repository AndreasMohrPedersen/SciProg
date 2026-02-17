r'''
Explain the difference between sum(range(1_000_000_000)) and sum(list(range(1_000_000_000))).
'''
# print(type(sum(range(1_000_000_000))))
# print( sum(list(range(1_000_000_000))))

def sums(n):
    if n == 0:
        return 0
    return n + sums(n-1)

print(sums(20))