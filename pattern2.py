#for 1
print("==================================")
for row in range(7):
    for column in range(5):
        if ((column ==2 and row!=6) or (row ==6) and (column>=0 and column<=4)) or ((column ==1 and row ==1) or (column == 0 and row ==2)):
            print("*",end =" ")
        else:
            print(end="  ")
    print()

print("==================================")

#for 3
print("====================================")
for row in range(7):
    for col in range(5):
        if((col==3 and row!=0))or((row==0 or row==3 or row==6))and(col<4):
            print("*",end =" ")
        else:
            print(end="  ")
    print()
print("=====================================")

#for 4
print("===================================")
for row in range(7):
    for col in range(5):
        if((col==3 and row!=0))or((row<5 and col==0))or((row==4 and col<4)):
            print("*",end =" ")
        else:
            print(end="  ")
    print()
print("======================================")

#for 5
print("===================================")
for row in range(7):
    for col in range(5):
        if((row == 0 or row == 3 or row == 6) and col < 4) or (col == 0 and (row < 4 or row == 6)) or (col == 4 and (row > 3 and row < 6)):
            print("*",end =" ")
        else:
            print(end="  ")
    print()
print("======================================")


#for 2
print("==================================")
for row in range(7):
    for column in range(5):
        if((row ==0 or row == 3 or row ==6)  or ((column == 4) and (row>0 and row<=3)) or((column == 0) and (row>=4 and row<=6))):
            print("*",end =" ")
        else:
            print(end="  ")
    print()

print("==================================")

#for 6
print("==================================")
for row in range(7):
    for col in range(5):
        if((col == 0 and row != 6) or(row == 0 or row == 3 or row == 6) and col < 4) or (col == 3 and (row > 3 and row < 6)):

            print("*",end =" ")
        else:
            print(end="  ")
    print()

print("==================================")

#for 7
print("=====================================")
for row in range(7):
    for col in range(5):
        if((row == 0 or row == 3 or row == 6) and col < 4) or(col == 3 and row != 6)  or (col == 0 and row != 6) or (col == 3 and (row > 3 and row < 6)):

            print("*",end =" ")
        else:
            print(end="  ")
    print()
 
print("===========================================")

