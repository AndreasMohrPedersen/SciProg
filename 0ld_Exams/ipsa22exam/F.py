r'''
    SELECT

    Write a function that reads a list of column names to extract from a table,
    and then reads a table, and extracts the required columns.

    Input:  Line 1: comma separated list of 1 or more columns to extract.
            Line 2: integer rows, the number of rows in the table.
            Line 3: comma separated list of column names in the table.
            Next rows lines: comma separated list of values for each table row.

            The table has between 1 and 10 columns, all columns have a
            unique column name, and there at most 100 rows in the table.
            At least one column should be extracted, and extracted columns
            are distinct.

    Output: For each row in the table, print a single line with the extracted
            column values in the requested order, separated by comma.

    Example:

      Input:  name,symbol
              5
              id,symbol,name,weight
              1,H,Hydrogen,1.008
              2,He,Helium,4.0026
              3,Li,Lithium,6.94
              4,Be,Beryllium,9.0122
              5,B,Boron,10.81

      Output: Hydrogen,H
              Helium,He
              Lithium,Li
              Beryllium,Be
              Boron,B
'''


# insert code
columns_to_find =input().split(',')
rows = int(input())
column_names = input().split(',')
table = [input().split(',') for _ in range(rows)]

idx = [i for i, col_name in enumerate(column_names) if col_name in columns_to_find]

for row in table:
    r=[]
    for i in idx:
        r.append(row[i])
    print(','.join(r))



# to indexes lists are the same
# indexes = []
# for name in columns_to_find:
#     for i in range(len(column_names)):
#         if name == column_names[i]:
#             indexes.append(i)    
# indexes = [i for name in columns_to_find for i in range(len(column_names)) if name == column_names[i]]

# for row in table:
#     r=[]
#     for index in indexes:
#         for i in range(len(row)):
#             if index == i:
#                 r.append(row[i])
#     print(','.join(r))