class tekskphb:
    def __init__(self,name,id,course,fee):
        self.name=name
        self.id=id
        self.course=course
        self.fee=fee
    def stddtls(self):
        print(self.name)
        print(self.id)
        print(self.course)
        print(self.fee)

x=tekskphb("rajitha",1101,"python","20,000")
x1=tekskphb("shiva",1102,"java","30,000")
x2=tekskphb("vijaya",1103,"data science","40,000")