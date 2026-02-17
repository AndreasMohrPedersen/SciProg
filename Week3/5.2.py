"""Given a list of first names first = ['Donald', 'Mickey', 'Scrooge'] and 
last names last = ['Duck', 'Mouse', 'McDuck'], use list comprehension, zip 
and sorted to generate an alphabetically sorted list of names 'lastname, 
firstname', i.e. generates the list 
['Duck, Donald', 'McDuck, Scrooge', 'Mouse, Mickey']."""

first = sorted(['Donald', 'Mickey', 'Scrooge'])
last = sorted(['Duck', 'Mouse', 'McDuck'])
zippedList = zip(last, first)

comprehentedList = [f'{lastname}, {firstname}' for lastname, firstname in tuple(zippedList)]
print(comprehentedList)
