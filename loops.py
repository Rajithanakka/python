#while loop
x=10
while x<20:
    print(x)
    x+=1

# while
x=1
while x<20:
    x+=1
    print(x)    


#for loop
x=["html","css","python","java script"]
for y in x:
    print(y)

#for loop1
x=["html","css","python","java script"]
for y in x:
    print(x)

 #for loop2
x=["html","css","python","java script"]
for y in x:
    print(y) 
    print(type(y))  

#while loop 
x=0
while(x<=11):
    print(x)
    x+=2

#using break
x=0
while(x<=11):
    print(x)
    if x==6:
        break
    x+=2




#pass in for loop
x=[20,30,100,300]
for y in x:
    pass

#break th loop
x=[20,30,100,300]
for y in x:
    print(y)
    if y==30:
        break
    
#continue the loop
x=[20,30,100,300]
for y in x:
    print(y)
    if y==30:
      continue
print(y)

#looping
x=0
while x<20:
    print(x)
    if x>10:
      break
    x+=2