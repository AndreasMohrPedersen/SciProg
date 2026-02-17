'''
    FREQUENT

    Print the most frequent integer(s) occurring in a list of integers.

    Input:  A single line with n space separated positive integers,
            where 1 <= n <= 100.

    Output: If the most frequent integer(s) occur x times in the input,
            print all integers occurring x times in the input,
            one integer per line, and in increasing order.

    Example:

      Input:  1 2 2 300 2 5 5 300 4 4 4 4 1 2

      Output: 2
              4
'''


# insert code
pass
input_list = input().split()
input_set = set(input_list)
zeroes = [0 for _ in range(len(input_set))]

input_dict = dict(zip(input_set, zeroes))

for integer in input_list:
        input_dict[integer]+=1
        
sorted_dict = dict(sorted(input_dict.items(), key=lambda x:int(x[0])))
# print(sorted_dict)

highest_value = max(input_dict.values())
for key, value in sorted_dict.items():
        if value == highest_value:
                print(int(key))