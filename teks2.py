for row in range(7):
    for col in range(35):
       if((col==0 or col==4) and (row!=0)) or ((row==0 or row==3) and (col>0 and col<4)) or((col==5)and(row>0 and row<6)or(row==0 or row==6)and(col>5 and col<9))or((col==10 or col==14))and(row!=0) or ((row==0 or row==3)and(col>10 and col<14)):
       
           print("*",end=" ")
       else:
           print(end="  ")

    print()