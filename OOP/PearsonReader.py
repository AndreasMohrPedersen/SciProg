"""
Implement a class PersonReader supporting the following methods:

input() asks the user for the name and year of birth of a person at shell prompt (using the builtin input function).

__str__ that returns the string 'name (year)' (e.g. to be used by the print method when applied to a PersonReader).

Example.

> M = PersonReader()
> M.input()
Name: Margrethe
Born: 1940
> print(M)
Margrethe (1940)
"""
class PersonReader:
    def __init__(self, name=None, birthday=None):
        self.name = name
        self.birthday = birthday
        
    def input(self):
        self.name = input('Name: ')
        self.birthday = input('Born: ')
        
    def __str__(self):
        return f"{self.name} ({self.birthday})"

M = PersonReader()
M.input()
print(M)