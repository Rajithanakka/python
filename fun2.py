def mobiles(*brands):
    print(brands[0])
mobiles("oppo","real me","redmi","oneplus")

def electronics(*brands):
    print(brands[0])
    print(brands[2])
electronics("oppo","redme","realme","oneplus")
electronics("lenovo","dell","hp","asuse")
electronics("lg","ifb","samsung","sony")

def elc(mobiles):
    for x in mobiles:
        print(x)
mobiles=["oppo","realme","redmi","oneplus"]
elc(mobiles)

def oprt(x):
    return 10*x
    return 10-x
print(oprt(20))
print(oprt(30))
