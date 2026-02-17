'''
    SUM AND BLANKS

    Print the number of input lines containing an integer and their sum.

    Input:  The first line contains an integer n, 1 <= n <= 100.
            The following n lines each contain a positive integer value or '-'.

    Output: A single line with two integers separated by a space.
            The first integer is the number of lines not containing '-',
            and the second integer is the sum of all lines not containing '-'.

    Example:

        Input:   3
                 2
                 -
                 5

        Output:  2 7
'''

# insert code
n=int(input())
lines = [input() for _ in range(n)]
sum=0
number_of_signs = 0
for line in lines:
        if line != '-':
                sum+=int(line)
        else:
                number_of_signs+=1
print(len(lines)-number_of_signs, sum) 

pass

