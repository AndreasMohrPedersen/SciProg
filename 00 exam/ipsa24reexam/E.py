'''
    POPULAR

    Your are given k groups, where each group contains a list of items, 
    possibly with repetitions. You have to list the items that appear in at
    least half of the groups in sorted order.

    In the below three groups, only COKE and WATER appears in at least half of
    the groups.
    
        Group 1      Group 2       Group 3
        ----------------------------------
        TEA          WATER         COKE
        COFFEE       COKE          WATER
        SPRITE       JUICE         COCOA
        PEPSI
        COKE
        PEPSI
        PEPSI

    Input:  The first line contains an integer k, 1 <= k <= 25, the number of
            groups. The next lines contains the content of the k groups. The 
            first line for each group is the number n of items in the group, 
            where 1 <= n <= 100, followed by n lines, the items in the group,
            one item per line. Each item is a string with capital letters only.

    Output: The items that appear in at least half of the groups in sorted order,
            one item per line. If no item appears in at least half of the groups, 
            print "NOTHING POPULAR".

    Example:

      Input:  3
              7
              TEA
              COFFEE
              SPRITE
              PEPSI
              COKE
              PEPSI
              PEPSI
              3
              WATER
              COKE
              JUICE
              3
              COKE
              WATER
              COCOA

      Output: COKE
              WATER
'''
import math

# insert code
pass
k= int(input())
# ns = {}
groups = {}
for i in range(k):
        # ns['n'+str(i+1)] =int(input())
        n=int(input())
        groups["group" + str(i+1)] = set([input() for _ in range(n)])

all_groups= []
for group in groups.values():
        all_groups.extend(list(group))#+list(group2)+list(group3)

# # print(all_groups)
dict = {name:0 for name in set(all_groups)}
for name in all_groups:
        dict[name]+=1
# print(dict)
# print(k//2)
res = []
for name, number in sorted(dict.items()):
        if k%2==0 and number>=k/2:
                res.append(name)
        elif k % 2!=0 and number>k//2:
                res.append(name)
# print(res)
if len(res)>0:      
        for i in sorted(res):
                print(i)
else:
        print('NOTHING POPULAR')      