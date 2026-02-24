class father:
    def __init__(self,land,home):
        self.land=land
        self.home=home
class mother:
    def __init__(self,gold,money):
        self.gold=gold
        self.money=money
    def mdtls(self):
        print(self.gold)
        print(self.money)
class child(father,mother):
    def __init__(self,land,home,gold,money):
        father.__init__(self,land,home)
        mother.__init__(self,gold,money)
    def cdtls(self):
        print(self.land)
        print(self.home)
        print(self.gold)
        print(self.money)
class child2(child):
    pass

x=child("2acrs","2bhk","2grms","2lack")
y=child2("xyz","abc","rtyty","fghh")

x.cdtls()
y.cdtls()