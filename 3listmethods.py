#indexing numbers
x=[20,30,50,100,200]
print(x)
print(type(x))

print(x[1])
print(x[3])

print(x[-1])
print(x[-3])

print(x[0:3])
print(x[1:3])
print(x[-4:-2])
print(x[-4:])

#length
x=[20,30,50,100,200]
print(len(x))

x=list((20,30,50,100,200))
print(x)
print(type(x))

#using insert method
x=[20,30,50,100,200]
x.insert(1,"python")
print(x)

x.insert(2,20.5)
print(x)

#using remove
x=[20,30,50,100,200]
x.remove(20)
print(x)

#using pop
x=[20,30,50,100,200]
x.pop(1)
x.pop(-1)
print(x)

#using append
x=[20,30,50,100,200]
x.append(300)
print(x)

#using extend
x=[20,30,50,100,200]
y=[20,100,200,250]
x.extend(y)
print(x)

#using clear in list
x=[20,30,50,100,200]
x.clear()
print(x)

#using copy in list
x=[20,30,50,100,200]
x.copy()
print(x)

#using reverse in list
x=[20,30,50,100,200]
x.reverse()
print(x)

#using sort
x=[20,30,50,100,200]
x.sort()
print(x)