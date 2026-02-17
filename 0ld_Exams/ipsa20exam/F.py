''' 
    MISSING RECTANGLE CORNER

    A rectangle has four corners (x1, y1), (x1, y2), (x2, y1) and (x2, y2),
    for four integers x1, x2, y1, and y2, where x1 != x2 and y1 != y2.
    Your task is to find the missing corner, given three of the corners.

    Input:  Three lines, each line containing two integers x and y,
            separated by a space, representing a corner point (x, y). 
            It is guaranteed that the three input points are the
            corners of a rectangle as defined above.

    Output: A single line with two integers x and y, separated by a space,
            representing the missing corner point (x, y).

    Example:

      Input:  2 5
              4 3
              4 5

      Output: 2 3
'''


pass  # write your code here
xs, ys = [], []

for i in range(3):
        x, y = map(int, input().split())
        xs.append(x)
        ys.append(y)

# generate all unique possible combinations of points
possible_points = set([(x,y) for x in xs for y in ys])
coordinates = set(zip(xs, ys))

missing_point, = possible_points-coordinates

print(*missing_point)