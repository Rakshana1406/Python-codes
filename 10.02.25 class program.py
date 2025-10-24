row=int(input())
col=int(input())
for i in range(1,row+1):
    for j in range(1,col+1):
        if i==1 or i==4 or i==7 or j==col:
            print("*",end=" ")
        else:
            print(" ",end="")
    print()        
