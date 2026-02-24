class grandfather:
    def __init__(self,land,vehicle,home):
        self.land=land
        self.vehicle=vehicle
        self.home=home
    def dtls(self):
        print(self.land)
        print(self.vehicle)
        print(self.home)
class father(grandfather):
    def __init__(self,land,vehicle,home):
        grandfather.__init__(self,land,vehicle,home)
class child(father):
    def __init__(self,land,vehicle,home):
        father.__init__(self,land,vehicle,home)
class subchild(child):
    def __init__(self,land,vehicle,home):
        child.__init__(self,land,vehicle,home)
x=subchild("2acrs","4wheelers","2bhk")
x.dtls()