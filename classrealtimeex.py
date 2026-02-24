class sncbdteks:
    def __init__(self,empname,empid,empsalary):
        self.empname=empname
        self.empid=empid
        self.salary=empsalary
    def teksempdtls(self):
        print(self.empname)
        print(self.empid)
        print(self.empsalary)
class kktplteks(sncbdteks):
    def __int__(self,empname,empid,empsalary):
        sncbdteks.__init__(self,empname,empid,empsalary)