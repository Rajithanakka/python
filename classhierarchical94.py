class parent:
    def __int__(self,surname,property):
        self.surname=surname
        self.property=property
    def pdtls(self):
        print("from father to child")
        print(self.surname)
        print(self.property)
class child1(parent):
    def __init__(self,surname,property):
        parent.__int__(self,surname,property)
        self.land="2acrs"
class child2(parent):
    def __init__(self,surname,property):
        parent.__int__(self,surname,property)
        self.vehicle="4wheeler"
class child3(parent):
    def __init__(self,surname,property):
        parent.__int__(self,surname,property)
        self.gold="2grms"

x=child1("xyz","home")
x1=child2("xyz","home")
x2=child3("xyz","home")

x.pdtls()
print("child1 property",x.land)
x1.pdtls()
print("child2 property",x1.vehicle)
x2.pdtls()
print("child3 property",x2.gold)