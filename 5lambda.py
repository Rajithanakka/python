x=lambda a:a+20
print(x(2))
print(x(30))

x=lambda a,b:a+b+20
print(x(2,3))
print(x(30,20))

x=lambda a,b,c:a+b+c+20
print(x(2,3,4))
print(x(30,20,10))

#upper method
x="python is very easy"
y=lambda string:string.upper()
print(y(x))

#lower method
x="PYTHON IS VERY EASY"
y=lambda string:string.lower()
print(y(x))