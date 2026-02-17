"""
HANDIN 6 (Ansestors)

    201810554 - Esben Havndrup Aagaard 
    201607872 - Andreas Mohr Pedersen

Reflection upon solution:
    Making the class Person it took a while to realize where to put None as the default value. 
    The assignement discription was the hardest to crack.
"""

class Person:
    def __init__(self, name = None, mother = None, father = None, born = None, died = None):
        self.name = name
        self.mother = mother
        self.father = father
        self.born = born
        self.died = died
    

    def __str__(self):
        return f"{self.name} {self.born}-{self.died}"

    def ancestor(self):
        if isinstance(self.father, Person):
            F = self.father.ancestor()
        else :
            F = "-"
        if isinstance(self.mother,Person):
            M = self.mother.ancestor()
        else : 
            M = "-"
        return (self.__str__(),F,M)

    
class AnnotatedPerson(Person):
    def __init__(self, name = None, mother = None, father = None, born = None, died = None,note =None):
        self.note = note
        Person.__init__(self,name,mother,father,born,died)
    def __str__(self):
        return f"{Person.__str__(self)} [{self.note}]"

    

louise_af_HK = Person('Louise of Hessen-Kassel', None, None, 1817, 1898)
christian_9  = Person('Christian 9.', None, None, 1818, 1906)
louise_af_SN = AnnotatedPerson('Louise of Sweden-Norway', None, None, 1851, 1926, 'born Princess of Sweden and Norway')
frederik_8   = Person('Frederik 8.', louise_af_HK, christian_9, 1870, 1947)
christian_10 = Person('Christian 10.', louise_af_SN, frederik_8, 1870, 1947)
ingrid       = AnnotatedPerson('Ingrid of Sweden', None, None, 1910, 2000, 'Queen of Denmark 1947-1970')
frederik_9   = Person('Fredrik 9.', None, christian_10, 1899, 1972)
margrethe_ii  = AnnotatedPerson('Margrethe II', ingrid, frederik_9, 1940, note='Queen of Denmark')


TheQueen = margrethe_ii.ancestor()


def root_function(tree,præfics = "--"):
        child = tree[0]
        parents = tree[1:]
        print(f"{præfics}{child}")
        for parent in parents:
            if isinstance(parent, tuple):
                root_function(parent, præfics = "  |"+præfics)
            else :
                print(f"  |{præfics}{parent}")
      
root_function(TheQueen)
