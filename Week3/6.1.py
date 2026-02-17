"""Write a method histogram that given a list of values, returns a list of pairs (value, frequency).
Example. histogram(['A', 'B', 'A', 'A', 'C', 'E', 'C']) should 
return [('A', 3), ('B', 1), ('C', 2), ('E', 1)].

Hint. Use a dictionary and the dictionary method get.

Note. In the standard library module collections the Counter method implements the same functionality.
import collections
histogram = list(collections.Counter(['A', 'B', 'A', 'A', 'C', 'E', 'C']).items())"""

"""solution"""
L = ['A', 'B', 'A', 'A', 'C', 'E', 'C']

def histogram(arg):
    hist = {}
    for i in arg:
        hist[i] = hist.get(i,0)+1
    return list(hist.items())
print(histogram(L))

"""dictionaries"""
# andreas = {'alder' : 27, 'højde' : 188, 'nationalitet':'DK', 'bopæl' : 'aarhus'}

# andreas['øjenfarve'] = 'brune'
# print(andreas.keys())
# for key, val in andreas.items():
#     print('Key: ', key, 'has value: ', val)