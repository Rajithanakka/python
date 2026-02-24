import array as arr
x=arr.array('i',[20,30,40])
print(x)

from array import*
x=arr.array('i',[20,30,40])
print(x)

import array
x=arr.array('i',[20,30,40])
print(x)

x=array.array('f',[20,30,40])
print(x)

#array length
x=array.array('d',[20,30,40])
print(x)
print(len(x))

#array index
x=array.array('d',[20.3,30.0,40.2])
print(x[0])
print(x[2])
print(x[-1])
print(x[-2])
print(x[0:3])
print(x[1:3])

#looping through an array
x=array.array('d',[20.2,30.3,40.4])
for y in x:
   print(y)

#add value in array
x=array.array('d',[20,30,40])
x[0]=10
print(x)


#extend array
x=array.array('d',[20.3,30.0,40.2])
x.extend([20.4,30.1,40.3])
print(x)

#insert an array
x=array.array('d',[20.3,30.2,40.1])
x.insert(1,50.2)
print(x)

#remove an array
x=array.array('d',[20.3,30.1,40.2])
x.remove(30.1)
print(x)

#pop an array
x=array.array('d',[20.1,30.2,40.4])
x.pop(0)
print(x)