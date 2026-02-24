x=(20,30,100)
print(x[0])
print(x[-2])
print(x[0:3])
print(x[-3:-2])
print(x[-3:])

#dict
emp={"name":"rajitha","id":20,"branch":"kphb"}
print(emp)
print(type(emp))

#update and add items in dict
emp={"name":"rajitha","id":20,"branch":"kphb"}
emp.update({"name":"raji"})
emp.update({"branch":"hitechcity"})
print(emp)

x={"name":"rajitha","id":20,"branch":"kphb"}
x.update({"name":"raji"})
x.update({"branch":"hitechcity"})
print(x)

#removing itenms in dict
emp={"name":"rajitha","id":20,"branch":"kphb"}
emp.pop("name")
print(emp)

#delete items in dict
emp={"name":"rajitha","id":20,"branch":"kphb"}
del emp["branch"]
print(emp)

#get values in dict
x={"name":"rajitha","id":20,"branch":"kphb"}
y=x.get("id")
print(y)

#access keys in dict
x={"name":"rajitha","id":20,"branch":"kphb"}
x.keys()
print(x)
