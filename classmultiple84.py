class father:
    def __init__(self,land,vehicle):
        self.land=land
        self.vehicle=vehicle
    def fdtls(self):
        print("there is all from father class")
        print("father property:",self.land)
        print("father property:",self.vehicle)
class mother:
    def __init__(self,gold,money):
        self.gold=gold
        self.money=money
    def mdtls(self):
        print("there is all from father class")
        print("mother property:",self.gold)
        print("mother property:",self.money)

class child1(father,mother):
    def __init__(self,land,vehicle,gold,money):
        father.__init__(self,land,vehicle)
        mother.__init__(self,gold,money)
class child2(father,mother):
    def __init__(self,land,vehicle,gold,money):
        father.__init__(self,land,vehicle)
        mother.__init__(self,gold,money)
c1= child1("2acrs","4wheelers","2grms","2lack")
c2= child2("2acrs","4wheelers","2grms","2lack")

c1.fdtls()
c1.mdtls()

c2.fdtls()
c2.mdtls()