for row in range(5):
    for col in range(70):
        if((col==0) or (row==0 and col<5) or (row==2 and col<5) or (col==4 and row<3) or(col==8 and row>1) or (col==6 and row<1) or (col==7 and row>0 and row<2) or(col==9 and row>0 and row<2) 
           or(col==10 and row<1) or(row==0 and col>11 and col<17) or(col==14) or(col==18) or(col==21) or(row==2 and col>17 and col<22) 
           or(row==0 and col>22 and col<27) or (col==23) or (col==26) or (row==4 and col>22 and col<27) or(col==28) or (col==32) or(col==29 and row>0 and row<2) or (col==30 and row>1 and row<3) or (col==31 and row>2 and row<4)    or(col==34) or (row==0 and col>33 and col<38) or (row==2 and col>33 and col<38)or(col==39) or (col==43) or (row==4 and col>38 and col<44) or(col==45) or(row==4 and col>44 and col<49) or(col==50) or (row==4 and col>49 and col<54)):  
            print("*",end=" ")  
        else:
            print(end="  ")
    print()