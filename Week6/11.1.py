class personReader:
    def __init__(self):
        self.name = None
        self.birthyear = None
    def input(self):
        self.name = input("Name: ")
        self.birthyear = input("birthyear: ")
    def __str__(self):
        return f"{self.name} ({self.birthyear})"
    
M = personReader()
M.input()
print(M)