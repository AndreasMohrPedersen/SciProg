'''
    KNOWN

    Assume we are given a list of pairs of names, where each pair denotes
    that the first person knows the second person. If a person is known by
    all other persons mentioned, we say that the person is "known". 
    Your task is to list all known persons in alphabetic order.

    The below list of pairs contains four names: Guido, Bjarne, Niklaus, and 
    Kristen. Guido is the only one that is known by the three others.

        Guido Bjarne
        Niklaus Guido
        Kristen Guido
        Bjarne Guido
        Niklaus Kristen

    Input:  The first line contains an integer k, the number of pairs where
            1 <= k <= 100. The following k lines contain two names a and b,
            separated by a space, denoting that a knows b. It is guaranteed 
            that all pairs are distinct and a != b for all pairs.

    Output: The list of all known persons in alphabetic order, separated by 
            spaces. If there are no known person output "-".

    Example:

      Input:  5
              Guido Bjarne
              Niklaus Guido
              Kristen Guido
              Bjarne Guido
              Niklaus Kristen
            
      Output: Guido             
'''


# insert code
num_of_pairs =5# int(input())
# pairs = [input().split() for _ in range(num_of_pairs)] # list of pairs

pairs = [['Guido', 'Bjarne'], ['Niklaus', 'Guido'], ['Kristen', 'Guido'], ['Bjarne', 'Guido'], ['Niklaus', 'Kristen']]
list_of_knowns = list(zip(*pairs))
print(list_of_knowns)

distinct_names = list(set(list_of_knowns[0]))
knowns = []
for name in distinct_names:
    count = 0
    for known in list_of_knowns[1]:
        if name == known:
            count+=1
        else:
            continue
    if count == len(distinct_names)-1:
        knowns.append(name)
sorted_knowns=sorted(knowns)
if sorted_knowns != []:
    print(' '.join(sorted_knowns))
else:
    print('-')