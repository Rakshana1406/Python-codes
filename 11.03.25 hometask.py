def pattern(num):
    a=["1"]
    for i in range(num-1):
        pp=a[-1].split()
        row=[]
        count=1
        for j in range(1,len(pp)):
            if pp[j]==pp[j-1]:
                count+=1
            else:
                row.append(str(count))
                row.append(pp[j-1])
                count=1
        row.append(str(count))
        row.append(pp[-1])
        a.append(" ".join(row))
    print("\n".join(a))
num=int(input("Enter the number : "))
pattern(num)
            
            
    
