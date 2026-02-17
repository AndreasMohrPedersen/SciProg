dimension = int(input('specify dimension of table: '))

table = f"" 
placeAllocated = 4

for i in range(0, dimension):
    if dimension >= 100:
        break
    for j in range(0, dimension):
        if i<1 and j<1:
            table += f" {'*':4}"
        elif i<1 and j>0:
            table += f"{j-1:4} "
        elif i>0 and j<1:
            table += f"{i-1:4} "
        else:
            table += f"{(i-1)*(j-1):4} "
    table += f" \n"

print(table)

# \documentclass{article}
# \begin{document}
#   \begin{figure}
#     \centering
#     \begin{tabular}{c|ccccc}
#       $*$ & 1 & 2 & 3 & 4 & 5 \\
#       \hline
#       1 & 1 & 2 & 3 & 4 & 5 \\
#       2 & 2 & 4 & 6 & 8 & 10 \\
#       3 & 3 & 6 & 9 & 12 & 15 \\
#       4 & 4 & 8 & 12 & 16 & 20 \\
#       5 & 5 & 10 & 15 & 20 & 25
#     \end{tabular}
#     \caption{Multiplication table}
#   \end{figure}
# \end{document}