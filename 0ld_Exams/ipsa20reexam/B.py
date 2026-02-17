'''
    INTERVAL SUM

    Input:

      A single line with two integers a and b, separated by space,
      where 1 <= a <= b <= 1_000_000.

    Ouput:

      A single line with the sum a + (a + 1) + ... + (b - 1) + b.

    Example:

      Input:  5 10

      Output: 45
'''


pass  # insert code here
a,b = map(int, input().split())
# a,b = 5,10
init_value=a
for i in range(1,b-a+1):
  init_value+=a+i
print(init_value)