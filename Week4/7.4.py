"""
The Python builtin function sum can compute the sum of a list of floats. In Python 
3.12 the numerical accuracy of sum for summing floats was improved by adopting Neumaier 
summation - see What’s New In Python 3.12 and Raimund Hettinger's posting #100425.

In this exercise you should try to reproduce this improvement.
a)  Create a function my_sum(L) that takes a list of floats and returns the sum 
    (without compensated summation), e.g.,

b)  Extend your function with compensated summation, e.g. using Neumaier summation, so that:

c)  Compare the output of your function against the builtin sum function for lists of 
    random floats, say 100 floats in the range [-0.5, 0.5].
"""
L = [1.0, 1/3, -1.0, -1/3]
#### a) ####
def my_sum(L):
    init = 0
    for i in range(len(L)):
        init +=L[i]
    return init
print(my_sum(L))
#### b) ####
"""Neumaier summation
function KahanSum(input)
    
    var sum = 0.0
    
    var c = 0.0
    
    for i = 1 to input.length do
        
        var y = input[i] - c
                 
        var t = sum + y
        
        c = (t - sum) - y
        
        sum = t
    // Next time around, the lost low part will be added to y in a fresh attempt.
    next i
    return sum
"""
    
"""Neumaier summation"""
def my_sum_compensated(L):
    # Prepare the accumulator.
    sum = 0.0
    # A running compensation for lost low-order bits.
    c = 0.0
    # The array input has elements indexed input[1] to input[input.length].
    for i in range(0, len(L)):
        # c is zero the first time around.
        y = L[i]-c
        # Alas, sum is big, y small, so low-order digits of y are lost.
        t = sum + y
        # (t - sum) cancels the high-order part of y;
        # subtracting y recovers negative (low part of y)
        c = (t - sum) - y
        # Algebraically, c should always be zero. Beware
        # overly-aggressive optimizing compilers!
        sum = t
    return sum
print(my_sum_compensated(L))# same answer as a) should be wrong??
