class electronics:
    def __init__(mobile,brand,cost):
        mobile.brand=brand
        mobile.cost=cost
    def mdtls(name):
        print("mobile brand",name.brand)
        print("mobile cost",name.cost)
x=electronics("vivo","20,000")
x.mdtls()