# A alphabet
for row in range(7): 
    for col in range(5):
       if((col==0 or col==4) and (row!=0)) or ((row==0 or row==3) and (col>0 and col<4)):
           print("*",end=" ")
       else:
           print(end="  ")

    print()


print("**********************************************************************")


#C alphabet
for row in range(7):
    for col in range(5):
        if((col==0) and (row>0 and row<6)) or ((row==0 or row==6) and(col>0 and col<5)):
            print("*",end="")
        else:
            print(end=" ")

    print()
    
print("*********************************************************************")

#for D
print("=============================")

for  row in range(7):
    for column in range(5):
        if ((column==0 or column==4) and (row!=0)) or  ((row==0 or row==6) and (column>0 or column<4)):
            print("*",end ="  ")
        else:
            print(end="    ")
    print()