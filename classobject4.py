class emp:
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary
    def dtls(self):
        print("employee name",self.name)
        print("employee id",self.id)
        print("employee salary",self.salary)

x=emp("adya",2231,20)
x.dtls()

x.salary=30
print("updated salary",x.salary)