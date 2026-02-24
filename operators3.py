##logical operators

#and operators    

x=20

print(x<30 and x>20)
print(x==20 and x<30)
print(x>20 and x<20)

x=20
y=30

print(x<30 and y>20)
print(x==20 and y<30)
print(x>20 and y<20)

#or operators

x=20
y=30

print(x<30 or y>20)
print(x==20 or y<30)
print(x>20 or y<20)

#not operators

x=20
y=30

print(not(x<30 or y>20))
print(not(x==20 or y<30))
print(not(x>20 or y<20))

print(x<30 and y<20 or x<40)

##bitwise operators
#and operator

print(6 & 3)
print(10 & 5)

#or operator
print(6 | 3)
print(10 | 5)

# not operator
print(6^3)
print(10^5)

#rightshift operator
x=10
y=5
print(x>>2)
print(y>>2)

print(x<<2)
print(y<<2)
