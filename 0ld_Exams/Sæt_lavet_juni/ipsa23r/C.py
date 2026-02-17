'''
    PYRAMID

    Your task is to read a line of text and print it as a pyramid, i.e., the 
    last output line is the input text, and each line above it is the line below
    it with the first and last character removed. Removed characters should 
    be printed as '.'. The first line contains either one or two input 
    characters, depending on if n is odd or even. 

    For the string ABCDEFGHIJKLMNOPQRSTUVWX of length 24 the output should be:

        ...........LM...........
        ..........KLMN..........
        .........JKLMNO.........
        ........IJKLMNOP........
        .......HIJKLMNOPQ.......
        ......GHIJKLMNOPQR......
        .....FGHIJKLMNOPQRS.....
        ....EFGHIJKLMNOPQRST....
        ...DEFGHIJKLMNOPQRSTU...
        ..CDEFGHIJKLMNOPQRSTUV..
        .BCDEFGHIJKLMNOPQRSTUVW.
        ABCDEFGHIJKLMNOPQRSTUVWX

    Input:  A string with n characters, where 1 <= n <= 25.

    Ouput: The pyramid of the input string, i.e., ceil(n / 2) lines, each 
           containing the n characters as described above.

    Examples:

      Input: 123456789
    
      Ouput: ....5....
             ...456...
             ..34567..
             .2345678.
             123456789
'''


# insert code
# pass
# text = "123456789"
text = input()#use this for actual exam to run the test
n = len(text)
assert 1<=len(text)<=25


for i in reversed(range((len(text)+1) // 2)):
    print('.' * i + text[i:n - i] + '.' * i)

# for i in reversed(range(len(text))):
#     print(i)#prints index number in reversed order
#     print(text[i])#prints letters instring in reversed ordre