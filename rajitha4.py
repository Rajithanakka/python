class teksamrpt:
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

x=teksamrpt("alekhya",1101,"python","20,000")
x1=teksamrpt("tarunya",1102,"java","30,000")
x2=teksamrpt("bhoomi",1103,"data science","40,000")