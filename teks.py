for row in range(7):
    for col in range(18):
        
     if((row==0 and col<5) or (col==2 and row<7) 
        or (col==6) or(row==0 and col>5 and col<9) or (row==3 and col>5 and col<9) or (row==6 and col>5 and col<9)or
        (col==10) or (row==0 and col>11 and col<13) or (row==3 and  col>10 and col<12) or  (row==3 and col>10 and col<12) or (row==6 and col>11 and col<13)
        or(row==0 and col>13 and col<18) or (col==14 and row<3) or (row==3 and col<18 and col>13) or (row==6 and col>13 and col<18) or col==17 and row>2):
            
         print("*",end=" ")
      
     else:
          print(end="  ")
    print()