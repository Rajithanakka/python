class parent:
    def __init__(self,surname,property):
        self.surname=surname
        self.property=property
    def pdtls(self):
        print("from father to child")
        print(self.surname)
        print(self.property)
class child1(parent):
    def __init__(self,surname,property):
        parent.__init__(self,surname,property)
        self.land="2acrs"
    def c1(self):
        print(self.land)
class child2(parent):
    def __init__(self,surname,property):
        parent.__init__(self,surname,property)
        self.vehicle="4wheeler"
    def c2(self):
        print(self.vehicle)

class child3(parent):
    def __init__(self,surname,property):
        parent.__init__(self,surname,property)
        self.gold="2grms"
    def c3(self):
        print(self.gold)

x=child1("xyz","home")
x1=child2("xyz","home")
x2=child3("xyz","home")

x.pdtls()
x.c1()
x1.pdtls()
x1.c2()
x2.pdtls()
x2.c3()