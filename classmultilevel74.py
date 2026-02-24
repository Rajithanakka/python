class grandfather:
    def __init__(self,land,vehicle,home):
        self.land=land
        self.vehicle=vehicle
        self.home=home
    def gdtls(self):
        print("these all are from grandfather to subchild")
        print(self.land)
        print(self.vehicle)
        print(self.home)
class father(grandfather):
    def __init__(self,land,vehicle,home):
        grandfather.__init__(self,land,vehicle,home)
    def fdtls(self):
        print("these alla are from father to subchild")
        print(self.land)
        print(self.vehicle)
        print(self.home)
class child(father):
    def __init__(self,land,vehicle,home):
        father.__init__(self,land,vehicle,home)
    def cdtls(self):
        print("these all are from child to subchild")
        print(self.land)
        print(self.vehicle)
        print(self.home)
class subchild(child):
    def __init__(self,land,vehicle,home):
        child.__init__(self,land,vehicle,home)
x=subchild("2acrs","4wheelers","2bhk")
x1=subchild("3acrs","2wheelers","2bhk")
x2=subchild("2crs","4wheelers","2bhk")

x.gdtls()
x1.fdtls()
x2.cdtls()