"""Write a program that prints the most frequent words containing at least six characters 
occurring in a text file. E.g. for the saxo.txt file it should print something like the below.

Hint. Use the sorted function to sort a list of tuples of the form (frequency, word), and 
try to use list comprehension to create such a list from a frequency dictionary.
"""
import re
txt = open('Week3/saxo.txt', encoding="utf8").read()
txt = txt.lower()
words = re.split('[^a-z]+', txt)

def histogram(arg):
    hist = {}
    for i in arg:
        hist[i] = hist.get(i,0)+1
    return list(hist.items())#returns list
wordDic = histogram(words)

invertedWordDic = sorted([i[::-1] for i in wordDic]) # inverts ordering of elements in tuples
sixLetterList = [i for i in invertedWordDic if len(i[1])>5][::-1]# picks out words longer than 5 letter


table = f"Rank Freq. Word\n====================\n"

for i in range(10):
    table += f"{i+1:2} {sixLetterList[i][0]:5}   {sixLetterList[i][1]:6}"
    table += f" \n"
print(table)