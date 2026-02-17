'''
    3-DISTINCT

    Given a string, print all distinct substrings containing exactly 
    3 distinct letters. For example, the string SUMMER has 5 such
    substrings: MER, MMER, SUM, SUMM, and UMME (in alphabetic order).

    Input:  A singe line with a string of length at most 100 and 
            only containing letters A-Z.

    Ouput:  All distinct substrings containing exactly 3 distinct letters,
            sorted in alphabetic order with one substring per line.

    Example:

      Input:  SUMMER

      Output: MER
              MMER
              SUM
              SUMM
              UMME
'''


# insert code
string = input()
n=len(string)
# string = 'SUMMER'


# strings = set()
# for i,letter in enumerate(string):
#     word = letter
#     for other_letter in string[i+1:]:
#         if len(set(word)) > 3:
#             break
#         if len(set(word)) < 3 or other_letter in word:
#             word += other_letter
#         if len(set(word)) == 3:
#             strings.add(word)
            
# for bob in sorted(list(strings)):
#     print(bob)
    
substrs = set()
for i in range(n): 
    for j in range(i + 1, n + 1):
        substr = string[i:j]
        if len(set(substr)) == 3:
            substrs.add(substr)


for substr in sorted(substrs):
    print(substr)