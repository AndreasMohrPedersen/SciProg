import unicodedata

inputtxt = open("Week7/unicode.txt", encoding="utf8").read()
inputFile = inputtxt.split("\n") 

try:
    searchInput = input('unicode search: ').upper()
    for i in range(len(inputFile)):
        if searchInput in inputFile[i]:
            r = inputFile[i].split(";")
            for j in range(len(r)):
                if searchInput in r[j]:
                    t = r[j].lower()
                    output = f"{r[j]}: {unicodedata.lookup(t)}"
                    print(output)
        else:
            raise ValueError('invalid unicode')
except ValueError:
    print('invalid unicode')