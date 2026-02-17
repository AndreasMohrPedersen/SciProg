students = open("Week7/students.txt", encoding="utf8").read()
examresults = open("Week7/examresults.txt", encoding="utf8").read()

"""students inputfile"""
listOfStudents = students.split("\n") 
studentID = []
for i in range(len(listOfStudents)):
    splitList = listOfStudents[i].split(";")
    studentID.append([splitList[0], splitList[1]])


"""examinputfile"""
listOfResults = examresults.split("\n")
grades = []
for i in range(len(listOfResults)):
    grades.append(listOfResults[i].split(";"))

"""append relevant information from grades to studentID"""
for i in studentID:
    total_grade = 0
    count = 0
    for j in grades:
        if i[0] == j[0]:
            total_grade += int(j[-1])
            count +=1
    if count != 0:
        i.append(f"{total_grade/count:.3}")
        i.append(f"{count}")
    else:
        i.append(f"{0.00}")
        i.append(f"{0}")

headlines = f"StudentID      Name           Avg           #COURSES"+"\n"
bar = f"="*(len(headlines)-1)+"\n"#-1 due to newline operator
content = f""
for i in range(len(studentID)):
    for j in range(len(studentID[0])):
        content +=f"{studentID[i][j]:15}"
    content += f"\n"
print(headlines+bar+content)
