def composite(c):
    if c<2:
        return False
    for i in range(2,c):
        if c%i==0:
            return True
    return False

def sum_digits(s):
    total=0
    for i in str(s):
        if composite(int(i)): #function call
            total+=int(i)
    return total        
n=int(input())
result=sum_digits(n) #function call
print(result)
