"""
HANDIN 10 (Randomwalk)

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution:

    The implementation of the generator was fairly simple and we did not really inquire any problems in that part
    of the assignment. 
    We did however struggele to figure out exactly how structure the data from or random walk generator in the
    correct way for imshow to take it.
"""

from random import randint
from collections import Counter
import numpy as np
import itertools
import matplotlib.pyplot as plt

def random_walk():
    x,y=0,0
    yield (x,y)
    while True:
        random_number = randint(1,4)
        if random_number==1:
            x+=1
        elif random_number==2:
            y+=1
        elif random_number==3:
            x-=1
        elif random_number==4:
            y-=1
        yield (x,y)
rand_walk= list(itertools.islice(random_walk(),0,1000,1))
    
x = [i[0] for i in rand_walk]
y = [i[1] for i in rand_walk]

max_dim= max(max(x)-min(x),max(y)-min(y))
zero_matrix = np.zeros((max_dim+1,max_dim+1))# matrix of zeroes of dimension max_idm


displaced_grid = [(x1-min(x), y1-min(y)) for x1,y1 in rand_walk]#displaces the grid 

for x2,y2 in displaced_grid:
    zero_matrix[y2][x2] +=1# adds 1 when area is step upon

data = np.flip(zero_matrix,axis=0)

plt.imshow(data,extent=[min(x),max_dim+1+min(x),min(y)-1,max_dim+min(y)])
plt.colorbar()
plt.show()               