#set

x={20,30,40,100}
print(x)

x={20,30,40,100,20}
print(x)

x={20,30,40,100,True,1}
print(x)

#length

x={20,30,40,100,True}
print(x)
print(len(x))

#set constructor

x=set((20,30,40,100,True))
print(type(x))

#add the values

x=set((20,30,40,100,True))
x.add(200)
print(x)

#clear the values

x=set((20,30,40,100,True))
x.clear()
print(x)

#remove the element in the set

x=set((20,30,40,100,True))
x.remove(100)
print(x)
