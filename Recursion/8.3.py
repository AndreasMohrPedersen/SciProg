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