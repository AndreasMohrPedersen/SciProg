"""
HANDIN 2 (palindrome)

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution:
    This assignment had the diffeculty to make the program compute fast enough. Our first approach was 
    to look at seven componants at the time, but this approach took to long to compute so we had to
    come up with something else. Instead the idea for identifying palindromes in the text was to go 
    through each letter in the string using a for loop an identify if there was a palindrome around 
    the letter. Here we found that we had to distinquish between palindromes of even and uneven length 
    and thus we ended up handling even and uneven palindromes separately.
    The last part of the program sorts the total list of palindromes and count how many times each
    palindrome is represented in the text.
"""
from string import ascii_letters, digits

s = open('Week2/saxo.txt', encoding="utf8").read()
s = s.lower()
s = ''.join([c for c in s if c in ascii_letters or c in digits])

palindromeUneven = []
palindromeEven = []
for j in range(0,len(s)):
    i = 1
    k = 1 
    while i <len(s)-j-1 and s[j-i] == s[j+i]:
        if i>=3:
            palindromeUneven.append(s[j-i:j+i+1])
        i += 1                  
    while k <len(s)-j-1 and s[j-k] == s[j+k-1]:
        if  k>=4:
            palindromeEven.append(s[j-k:j+k])
        k += 1
totalPalindromes = palindromeUneven + palindromeEven

palList = []
for i in totalPalindromes:
    if i not in palList:
        palList.append(i)


palindromesList = []
for i in range(0,len(palList)):
    count = 0
    for j in range(len(totalPalindromes)):
        if palList[i] == totalPalindromes[j]:
            count += 1
    palindromesList.append(f"{palList[i]}: {count}")
    count = 1
print("Table of distinct palindromes:")
table = ""
for i in range(0, len(palindromesList)):
    table += f"{palindromesList[i]:16}"
    if (i+1) % 5 == 0:
        table += "\n"
print(table)
print(f"Total number of palindromes: {len(totalPalindromes)}")
print(f"Number of distinct palindromes: {len(palindromesList)}")