'''
    VOWEL SORTING

    In this problem you are given n words, and are going to sort the
    words by the number of distinct vowels (AEIOUY) in increasing
    order.  Words with the same number of distinct vowels, should be
    sorted alphabetically.

    Input:

      The first line contains a positive integer n, where n <= 100.
      The following n lines each contain a non-empty word only
      containing characters 'A'-'Z', and each word has at most
      25 characters.

    Ouput:

      The input strings sorted in increasing order with respect to
      the number of distinct vowels. Words with an equal number of
      distinct vowels are sorted alphabetically.

    Example:

      Input:  5
              HELLOWORLD
              ABRACADABRA
              AARHUSUNIVERSITY
              HELLO
              OSLO

      Output: ABRACADABRA
              OSLO
              HELLO
              HELLOWORLD
              AARHUSUNIVERSITY

      In the example 'ABRACADABRA' and 'OSLO' only contain one
      distinct vowel, 'A' and 'O', respectively.  'HELLO' and
      'HELLOWORLD' both contain the two vowels 'O' and 'E', and
      finally 'AARHUSUNIVERSITY' contains the five vowels 'A', 'E',
      'I', 'U' and 'Y'.
'''


pass  # insert code here
n=int(input())
words = sorted([input() for _ in range(n)])
# zeroes = [0 for _ in range(n)]
vowels = 'AEIOUY'

dictionary = {word:0 for word in words}

for word in words:
  for letter in set(word):
    if letter in vowels:
      dictionary[word]+=1

dictionary = sorted(dictionary.items(), key=lambda x:(x[1], x[0]))

for word, num in dictionary:
  print(word)



## make dictionary ##
# dictionary = dict(zip(words, zeroes))

# for word in words:
#   for vowel in vowels:
#     if vowel in word:  
#       dictionary[word] += 1

# sorted_dictionary=dict(sorted(dictionary.items(), key=lambda x:x[1]))

# for word, vowels in sorted_dictionary.items():
#   print(word)