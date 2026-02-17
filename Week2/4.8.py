"""
ORICD (Open Researcher and Contributor ID) assigns to researches a unique 
identifier, e.g., the ORCID of Stephen Hawkings is 0000-0002-9079-593X. 
An identifier consists of four blocks of digits, except for the last character 
in the last block that can also be X representing the value 10. The blocks are 
separated by the character -. The last digit in an ORCID is a checksum value, 
and a valid ORCID x0x1x2x3-x4x5x6x7-x8x9x10x11-x12x13x14x15 must satisfy:

(x0 * 2^15 + x1 * 2^14 + ··· + x14 * 2^1 + x15 * 2^0) mod 11 = 1

Write a program that asks for an ORCID, and checks if it is a valid ORCID, 
i.e. checks if the length, format, and checksum are correct.

Hint. You can use the string method isdigit() to test if a string is a digit, 
e.g. '7'.isdigit() returns True, and in the above "mod" denotes the modulo operation 
that returns the remainder by division, that in Python can be computed using the % 
operator, e.g. 8 % 5 == 3.
"""

import random
#generate oricd:
# oricd = input('Write ORICD: ')
oricd = "1232-3452-5632-211X" 
xs = [i for i in oricd]
print(xs)
    
digits = []
for i in range(len(xs)):
    if xs[i].isdigit() == True:  
        digits.append(int(xs[i]))
    elif xs[i] == 'X':
        digits.append(10)
        
ORICD = 0
for i in range(0,len(digits)):
    ORICD += digits[i]*2**(15-i-1)

if ORICD % 11 == 1:
    print("ORICD approved")
else:
    print("ORICD NOT approved")