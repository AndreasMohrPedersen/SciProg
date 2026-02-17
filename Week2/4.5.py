import random
#Test:
while True:
    x, y, z, i, j, k = [random.randint(-100, 100) for _ in range(6)]

    if z == 0 or k == 0:  # skip illegal input
        continue

    r = range(x, y, z)[i:j:k]

    # insert your code here
    r = range(x, y, z)[i:j:k]
    a = r.start
    b = r.stop
    c = r.step

    print(f'range({x}, {y}, {z})[{i}:{j}:{k}] = {r}')

    if r != range(a, b, c):
        print('Wrong range: a b c =', a, b, c)
        break

