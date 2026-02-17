"""Create a recursive function binary(n, k) that returns a list of all binary strings 
of length n and containing k ones (0 ≤ k ≤ n).

E.g. binary(5, 3) should return the list ['00111', '01011', '01101', '01110', 
'10011', '10101', '10110', '11001', '11010', '11100'] (in any order)"""
import random

# def string_sum(s):
#     return sum([int(i) for i in s])

# def binary(n,k):
#     str = ""#.zfill(n)
#     if len(str) == 1:
#         return ["0", "1"]
#     return [[f"{j}{i}" for j in binary(n,k) for i in binary(n, k-1)] if string_sum(f"{j}{i}") == k]
    
# print(binary(5,3))

# print(list(f"{j}{i}" for j in ["0", "1"] for i in ["0", "1"]))# if string_sum(f"{j}{i}") == 1))
# print([f"{n}{m}" for n in ["0", "1"] for m in [f"{j}{i}" for j in ["0", "1"] for i in ["0", "1"]] if string_sum(f"{n}{m}")==2])

def binary(n, k):
    #conditions for breaking func
    if k == 0:
        return ['0' * n]
    if k == n:
        return ['1' * n]
    if n == 1:
        return ['1'] if k == 1 else ['0']

    result = []
    for string in binary(n - 1, k):
        result.append('0' + string)
    for string in binary(n - 1, k - 1):
        result.append('1' + string)
    return result

print(binary(2,1))