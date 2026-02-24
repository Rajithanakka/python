class vehicle1:
    def __init__(self,gares,wheeler):
        self.gares=gares
        self.wheeler=wheeler
class vehicle2:
    def __init__(self,breaks,fuel):
        self.breaks=breaks
        self.fuel=fuel
class car(vehicle1,vehicle2):
    def __init__(self,gares,wheels,breaks,fuel):
        vehicle1.__init__(self,gares,wheels)
        vehicle2.__init__(self,breaks,fuel)
    def cdtls(self):
        print(self.gares)
        print(self.wheeler)
        print(self.breaks)
        print(self.fuel)

c=car("6gares","4wheels","2breaks","diesel")
c.cdtls()