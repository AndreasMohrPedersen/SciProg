
try:
    inputFileName = input('Input file name: ')
    input_matrix = open("Week7/"+inputFileName+".txt", encoding="utf8").read()
    
    """creating matrix as list of list:"""
    s = input_matrix.split("\n")
    inputMatrix = []
    for i in range(len(input_matrix.split("\n"))):
        inputMatrix.append(s[i].split(";")) 

    """invalid matrix error"""
    for i in range(len(inputMatrix)):
        if len(inputMatrix[0]) != len(inputMatrix[i]):
            raise Exception("Invalid Matrix")
            
    
    """transposed matrix"""
    transposedMatrix = [[inputMatrix[j][i] for j in range(len(inputMatrix))] for i in range(len(inputMatrix[0]))]

    """matrix_to_string"""
    transposedString = f""
    for i in range(len(transposedMatrix)):
        for j in range(len(transposedMatrix[0])):
            if j<len(transposedMatrix[0])-1:
                transposedString += f"{transposedMatrix[i][j]}"
                transposedString += f";"
            elif j == len(transposedMatrix[0])-1:
                transposedString += f"{transposedMatrix[i][j]}"
        transposedString += f"\n" 

    """writes to txt file"""
    newFileName = input("Name of new file: ")
    newFile = open("Week7/"+newFileName+".txt", "x")#possibly "w"
    newFile.write(transposedString)
    newFile.close()

except FileNotFoundError:
    print("File could not be found")
except FileExistsError:
    print("File already exists")
except Exception:
    print("Invalid matrix")