import numpy as np
from scipy.optimize import linprog
"""
HANDIN 8 - longest common subsequence

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution:
    The primary challenge was to set up the problem such that it could be solved following the example from the
    lecture. This meant extrating the relevat information from the list "edges" which an be done fairly simple 
    using either loops or list comprehension.
    We ended up making these "extraction" loops into function such that they could be reused for the second part
    of the assigment. 
    
    One challenge was to work with numpy arrays(needed by linprog) which behave a little different to regular 
    lists. However we found that the problem could just be solved using regulars lists and the turned into 
    numpy arrays at the end.
    
    For part b) the challenge was to implement the extra set of constraint into the algorithm from part a). Here we 
    are instead interested in minimising the cost of going through the flow chart. This meant adding the extra 
    constraints to the A_eq matrix and b_eq vector respectively. 
"""

#### A ####
print("#### part a ####")
edges = [
        ('A', 'C', 4),
        ('A', 'B', 3),
        ('C', 'E', 1),
        ('C', 'D', 1),
        ('B', 'E', 3),
        ('B', 'D', 1),
        ('E', 'D', 3),
        ('E', 'F', 1),
        ('D', 'F', 5)
        ]
source ='A'
sink = 'F'

def gen_nodes(edges, source, sink):
    return sorted(set([edges[i][0] for i in range(len(edges)) if edges[i][0]!=source and edges[i][0]!=sink]))#set makes sure we only have one instance of each element i list
# conservation = []
# for i in range(len(nodes)):
#     conservation.append([])
#     for j in range(len(edges)):
#         if edges[j][0]==nodes[i]:
#             conservation[i].append(1)
#         elif edges[j][1]==nodes[i]:
#             conservation[i].append(-1)
#         else:
#             conservation[i].append(0)
# conservation = np.array(conservation) 

def gen_conservation(edges, nodes):
    conservation_lc = [[1 if edge[0]==node else -1 if edge[1]==node else 0 for edge in edges] for node in nodes] #using list comprehension 
    return conservation_lc  #cannot be np.array due to part two

def gen_sinks(edges, sink): 
    sinks_lc = [1 if edge[1]==sink else 0 for edge in edges]
    return np.array(sinks_lc)
def gen_capacity(edges):
    capacity_lc = [edge[2] for edge in edges]
    return np.array(capacity_lc)

nodes = gen_nodes(edges, source, sink)
conservation = np.array(gen_conservation(edges,nodes))
sinks = gen_sinks(edges,sink) #coefficient for equation to be minimised(that is x7 and x8)
capacity = gen_capacity(edges)
b_eq = np.zeros(conservation.shape[0])

res = linprog(-sinks,
                A_eq=conservation,
                b_eq=b_eq,
                A_ub=np.eye(capacity.size),
                b_ub=capacity)
print(f"    Max flow:   {res.fun}")

#### B ####
print("#### part b ####")
edges = [
    ('A', 'C', 4, 1),
    ('A', 'B', 3, 1),
    ('C', 'E', 1, 1),
    ('C', 'D', 1, 1),
    ('B', 'E', 3, 1),
    ('B', 'D', 1, 1),
    ('E', 'D', 3, 0),
    ('E', 'F', 1, 1),
    ('D', 'F', 5, 2)
]

source = 'A'
sink = 'F'
flow = 4

cost = np.array([edge[3] for edge in edges])#list of cost

sinks = gen_sinks(edges,sink)
capacity = gen_capacity(edges)

nodes = gen_nodes(edges, source, sink)
conservation = gen_conservation(edges,nodes)
conservation.append(sinks)

A_eq = np.array(conservation)# rhs of conservation constraints(constraints withequal sign)
b_eq = np.array([0 for i in range(len(A_eq))])
b_eq[-1]=flow #lhs of conservation constraints

res = linprog(cost, # want to minimize cost
                A_eq=A_eq,
                b_eq=b_eq,
                A_ub=np.eye(capacity.size),
                b_ub=capacity)
print(f"    Total costs:    {res.fun}\n    Total flow:  {res.x[-1] + res.x[-2]}")