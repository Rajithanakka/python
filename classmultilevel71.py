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
    pass
class child(father):
    pass
x=child("2acrs","4wheelers","2bhk")
x.dtls()