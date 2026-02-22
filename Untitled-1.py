def pattern(r,c):
    for i in range(0,(2*r)+1):
        for j in range(0,(2*c)+1):
            if(i%2!=0 and j%2!=0):
                print(".",end=" ")
            elif(i%2==0 and j%2!=0):
                print("-",end=" ")
            elif(i%2==0 and j%2==0):
                print("+",end=" ")
            elif(i%2!=0 and j%2==0):
                print("|",end=" ")
            else:
                print("*")
        print()
r=int(input("Enter Row:")) 
c=int(input("Enter Column:"))       
pattern(r,c)
