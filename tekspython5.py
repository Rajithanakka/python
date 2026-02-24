for row in range(5):
    for col in range(70):
        if((row==0 and col<5) or(row==2 and col<5) or (row==4 and col<5) or (col==0 and row>0 and row<2) or(col==4 and row>2 and row<4) or(row==0 and col<11 and col>5) or(col==8)or(col==12 and row>0) or (col==15 and row>0) or(row==0 and col>12 and col<15) or (row==2 and col>12 and col<15) 
           or(col==17) or (row==0 and col>17 and col<21) or(row==4 and col>17 and col<21)or(col==22) or (col==23 and row>1 and row<3) or (col==24 and row>0 and row<2) or (col==25 and row<1) or (col==24 and row>2 and row<4)or (col==25 and row>3)): 
            print("*",end=" ")
         
        else:
          print(end="  ")
    print()