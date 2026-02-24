class emp:
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary

    def dtls(self):
       print(self.name)
       print(self.id)
       print(self.salary)

x=emp("adya",22301,20)
x1=emp("keerthi",22302,30)
x2=emp("divya",22303,40)

x.dtls()
x1.dtls()
x2.dtls()