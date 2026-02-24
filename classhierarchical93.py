class father:
    def __int__(self,surname,property):
        self.surname=surname
        self.property=property
    def fdtls(self):
        print(self.surname)
        print(self.property)
class child1(father):
    def __init__ (self,surname,property):
        father.__int__(self,surname,property)
class child2(father):
    def __init__(self,surname,property):
        father.__int__(self,surname,property)
                        


c1=child1("xyz","home")
c2=child2("xyz","home")


c1.fdtls()
c2.fdtls()