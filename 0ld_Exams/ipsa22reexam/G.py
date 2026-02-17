'''
    KEYBOARD

    Assume the placement of letters on a keyboard is described as

        Q..W..E..R..T..Y..U..I..O..P
        .A..S..D..F..G..H..J..K..L..
        ..Z..X..C..V..B..N..M.......

    where '.' indicates spaces between keys. We define the (Manhattan)
    distance between two keys to be the number of columns plus rows to
    be moved from getting from one key to the other, e.g. from 'S' to
    'C' one has to move 4 columns to the right and 1 row down, i.e.
    the distance is 4 + 1 = 5. 

    Input:  The first line contains an integer n, the number of rows
            in the layout. Then follows n lines describing the layout
            of the n rows of the keyboard layout, where 1 <= n <= 10.
            All rows have equal length and only contain '.' and a subset
            of the letters 'A' to 'Z'.  A letter occurs at most once on
            the keyboard.

    Output: A distance table between all pairs of keys.
            Rows and columns should be sorted alphabetically.

    Example:

      Input:  3
              A.B.C
              .D.E.
              F.G.H

      Output:    A  B  C  D  E  F  G  H
              A  0  2  4  2  4  2  4  6
              B  2  0  2  2  2  4  2  4
              C  4  2  0  4  2  6  4  2
              D  2  2  4  0  2  2  2  4
              E  4  2  2  2  0  4  2  2
              F  2  4  6  2  4  0  2  4
              G  4  2  4  2  2  2  0  2
              H  6  4  2  4  2  4  2  0
'''
# n = int(input())
# keyboard = [list(input())  for _ in range(n)]
# n = 3
# keyboard = [['A', '.', 'B', '.', 'C'], ['.', 'D', '.', 'E', '.'], ['F', '.', 'G', '.', 'H']]

# list_keys = sorted([keyboard[i][j] for i in range(len(keyboard)) for j in range(len(keyboard[i])) if keyboard[i][j] !='.'])

# manhatten_sums = []
# for r1, row1 in enumerate(keyboard):
#         for i,key1 in enumerate(row1):
#                 for r2, row2 in enumerate(keyboard):
#                         for j,key2 in enumerate(row2):
#                                 if key1!='.' and key2!='.':
#                                         manhatten_sums.append((key1, key2, abs(j-i)+abs(r2-r1)))
# print('  '+' '.join(list_keys))
# # print(manhatten_sums)
# ## print table ##
# manhatten_sums_sorted =sorted(manhatten_sums)
# j=0
# for i in list_keys:
#         line_in_table = f'{i}' 
#         while manhatten_sums_sorted[j][0]==i:
#                 line_in_table += f' {manhatten_sums_sorted[j][2]}'
#                 if j== len(manhatten_sums_sorted)-1:
        
#                      break  
#                 else:
#                         j+=1
#         print(line_in_table)

## optimised solution ##
n = int(input())
keyboard = [input() for _ in range(n)]
# n = 3
# keyboard = ['A.B.C', '.D.E.', 'F.G.H']

## make dictionary of key coordinates ##
keys ={key: (i,j) for i, row in enumerate(keyboard) for j, key in enumerate(row) if 'A'<=key<='Z'}

## print table ##
print(' ', ' '.join(sorted(keys.keys())))
for key1, (i1,j1) in sorted(keys.items()):
        print(key1, *[abs(i1-i2)+abs(j1-j2) for key2, (i2,j2) in sorted(keys.items())])