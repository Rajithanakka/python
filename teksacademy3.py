for row in range(5):
    for col in range(70):
        
     if((row==0 and col<5) or (col==2 and row<5) 
        
        or (col==6) or(row==0 and col>5 and col<9) or (row==2 and col>5 and col<9) or (row==4 and col>5 and col<9)or
        
        (col==10) or (row==0 and col>11 and col<13) or (row==1 and col>10 and col<12) or  (row==3 and col>10 and col<12) or (row==4 and col>11 and col<13)
        
        or(row==0 and col>13 and col<18) or (col==14 and row<2) or (row==2 and col<18 and col>13) or (row==4 and col>13 and col<18) or (col==17 and row>1)
        
        or(col==19 and row>0) or (col==22 and row>0) or (row==2 and col>18 and col<23) or (row==0 and col>19 and col<22)
        
        or(col==24) or (row==0 and col>23 and col<27) or (row==4 and col>23 and col<27)
        
        or (col==28 and row>0) or (col==31 and row>0) or (row==2 and col>27 and col<32) or(row==0 and col>28 and col<31) or
        
        (col==33) or (row==0 and col>32 and col<36) or (row==1 and col>35 and col<37) or (row==2 and col>35 and col<37) or (row==3 and col>35 and col<37) or (row==4 and col>33 and col<36)
        
        or (col==38)or (row==0 and col>37 and col<41) or (row==2 and col>37 and col<41) or (row==4 and col>37 and col<41)
        
        or(col==42) or (col==46) or (col==43 and row>0 and row <2) or (col==44 and row>1 and row<3) or (col==45 and row>0 and row<2)
        
        or (col==50 and row>1) or (col==48 and row<1) or (col==49 and row>0 and row<2) or (col==51 and row>0 and row<2) or (col==52  and row<1)):
            
         print("*",end=" ")
      
     else:
          print(end="  ")
    print()