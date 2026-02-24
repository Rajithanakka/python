#conditional statements

x=20
if x>30:
    print("x is less than 30")

elif x>40:
    print("x is greater than 30")        
    
elif x<40:
    print("x is less than 40")

elif x==50:
    print("x is equal to 50")

elif x>30:
    print("x is greater than 30")        
    
else:
    print("the above condition is false")
    


#logical operators

x=20
if x>30 and x<50:
    print("x is less than 30")

elif x>40 and x==20:
    print("x is greater than 30")        
    
elif x<50 or x>90:
    print("x is equal to 50")

elif x>30 and x<100 or x>20:
    print("x is greater than 30")        
    
else:
    print("the above condition is false")

#nested if

x=20
if x==20:
    print("a")
    if x<30:
        print("b")
        if x<90:
            print("c")
            if x>40:
                print("d")

#nested if & elif condition
x=20
if x>30:
    print("a")
    if x<40:
        print("b")
    elif x==20:
        print("c")