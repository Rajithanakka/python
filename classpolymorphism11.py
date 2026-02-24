class mobiles:
    def __init__(self,brand,cost):
        self.brand=brand
        self.cost=cost
    def mdtls(self):
        print(self.brand)
        print(self.cost)
class laptops:
    def __init__(self,brand,cost):
        self.brand=brand
        self.cost=cost
    def ldtls(self):
        print(self.brand)
        print(self.cost)

x=mobiles("vivo","20,000")
y=laptops("dell","50,000")

x.mdtls()
y.ldtls()