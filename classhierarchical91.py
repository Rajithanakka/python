class parent:
    def __int__(self,surname,property):
        self.surname=surname
        self.property=property
    def pdtls(self):
        print(self.surname)
        print(self.property)
class child1(parent):
    pass
class child2(parent):
    pass 
class child3(parent):
    pass

x=child1("xyz","home")
x1=child2("xyz","home")
x2=child3("xyz","home")

x.pdtls()
x1.pdtls()
x2.pdtls()