num=int(input("Enter the number : "))
middle=num//2
for i in range(1,num+1):
    if i<=middle+1:
        space=i-1
    else:
        space=num-i
    print(' '*space,end='')
    print(i,end='')
    gap=(num-2*space-2)
    if gap>=0:
        print(' '*gap,end='')
        print(i,end='')
    print()    
