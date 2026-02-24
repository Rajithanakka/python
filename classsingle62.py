class father:
    def __init__(self,land,vehicle,home):
        self.land=land
        self.vehicle=vehicle
        self.home=home
    def dtls(self):
        print("these all properties come from father")
        print(self.land)
        print(self.vehicle)
        print(self.home)
class child(father):
    def __init__(self,land,vehicle,home):
        father.__init__(self,land,vehicle,home)
        self.gold="2grms"

x=child("2acrs","4wheelers","2bhk")

x.dtls()

print("child property",x.gold)