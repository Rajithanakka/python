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
class child1(father):
    pass
c=child1("2acrs","2wheelers")
c.fdtls()