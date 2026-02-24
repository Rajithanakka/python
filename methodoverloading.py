class a:
    def __init__(self,a):
        self.a=a

    def __init__(self,other):
        return a(self.a+other.a)
    
obj1=a(10)
obj2=a(20)

obj3=obj1*obj2

print(obj3.a)