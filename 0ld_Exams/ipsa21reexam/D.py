'''
    DOMINANCE

    Write a function dominance(L) that determines if a list of integers L,
    contains most positive, negative or zero values.

    Input:  A line containing a Python list of at most 100 integers.

    Output: A single line containing one of the words 'positive',
            'negative', 'zero', 'draw'. If there are more positive
            integers than negative integers and more positive integers
            than zero values, then 'positive' should be returned.
            Similarly 'negative' or 'zero' should be returned, if
            negative or zero values are most frequent. If there is
            not a unique most frequent answer, then 'draw' should be
            returned.

    Example:

      Input:  [-1, -2, 42, 42, 0, -3]

      Output: negative

    Note: The below code already handles input and output.
'''


def dominance(L):
    negative, zero, positive = 0,0,0
    for number in L:
      if number<0:
        negative +=1
      elif number==0:
        zero +=1
      # if number>0:
      else:
        positive +=1
        
    if negative > zero and negative > positive:
      return 'negative'
    elif zero > negative and zero > positive:
      return 'zero'
    elif positive > zero and positive > negative:
      return 'positive'
    else:
      return 'draw'
  
    # dictionary = {'negative': 0, 'zero': 0, 'positive':0}
    # for number in L:
    #   if number<0:
    #     dictionary['negative'] +=1
    #   elif number==0:
    #     dictionary['zero'] +=1
    #   else:
    #     dictionary['positive'] +=1   
    # if len(list(set(list(dictionary.values()))))==1:
    #   return 'draw'
    # else:
    #   return max(dictionary, key=dictionary.get)      


# def dominance(L):
#     # insert code

#     pass

# #> solution
#     positive = sum(e > 0 for e in L)
#     negative = sum(e < 0 for e in L)
#     zero = sum(e == 0 for e in L)
        
#     if positive > max(zero, negative):
#         return 'positive'
#     if negative > max(zero, positive):
#         return 'negative'
#     if zero > max(positive, negative):
#         return 'zero'
#     return 'draw'


L = eval(input())
# L = [-1, 0, 1]#[-3,0,3,0,-2,2,0,-2,0,3]
print(dominance(L))
