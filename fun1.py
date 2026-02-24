def divya():
    print("python is very easy")
    print("python is very easy to learn")
divya()
divya()
 
def emp(name,id,salary):
    print(name)
    print(id)
    print(salary)
emp("adya",22301,"20")
emp("divya",22302,"30")

def std(name="ashu"):
    print(name)
std("adya") 
std()   

def  std(**dtls):
    print(dtls["name"])
    print(dtls["id"])
std(name="adya",id="2301")
std(name="ashu",id="2302")

def mobiles(*brands):
    print(brands[0])
mobiles("oppo","real me","redmi","oneplus")