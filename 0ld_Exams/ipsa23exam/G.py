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
### se også løsning lavet i 'sær_lavet_juni' ###
n = int(input())
list_of_pairs = [input().split() for _ in range(n)]

distinct_names = []
for i in list_of_pairs:
        if i[0] not in distinct_names:
                distinct_names.append(i[0])
 
## make dictionary ##
name_dict = {name:0 for name in distinct_names}

for pair in list_of_pairs:
        name_dict[pair[1]] += 1

knowns = []
for key,value in name_dict.items():
        if value == len(distinct_names)-1:                
                knowns.append(key)
if len(knowns)==0:
        print('-')
else:
        print(*sorted(knowns))