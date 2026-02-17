"""
Write a function str_sort that sorts a list of strings, such that the strings are sorted 
with respect to the number of distinct letters ('a' - 'z') there are in the strings. 
Strings with an equal number of distinct letters after converting to lower case should 
appear in alphabetical order.

Example.

str_sort(['AHA', 'Oasis', 'ABBA', 'Beatles', 'AC/DC', 'B. B. King', 'Bangles', 'Alan Parsons'])
should return

['ABBA', 'AHA', 'AC/DC', 'Oasis', 'B. B. King', 'Beatles', 'Alan Parsons', 'Bangles']`.
Hint. Use len(set(X)) to find the number of different elements in a list X."""

names = ['AHA', 'Oasis', 'ABBA', 'Beatles', 'AC/DC', 'B. B. King', 'Bangles', 'Alan Parsons']

def str_sort(L):
    noblanks = [i.replace(" ", "") for i in L] #removes blanks from strings
    distinct = [len(set(i.lower())) for i in noblanks]
    zipped_list = list(zip(distinct, L))
    new_list = [i[1] for i in sorted(zipped_list)]
    return new_list

print(str_sort(names))