class mobiles:
    def __init__(self,brand,cost):
        self.brand=brand
        self.cost=cost
    def dtls(self):
        print(self.brand)
        print(self.cost)
class latestversion(mobiles):
    def __init__(self,brand,cost):
        mobiles.__init__(self,brand,cost)

x=latestversion ("vivo","40,500")
x.dtls()