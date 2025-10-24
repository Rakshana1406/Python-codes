#Question 1

arr=list(map(int,input("Enter the elements : ").split()))
k=int(input("Enter the largest element you want : "))
arr.sort(reverse=True)
l=arr[k-1]
print(f"The {k} largest element is {l}")

#Question 2

num=int(input("Enter the number : "))
s=str(num)
total=0
length=len(s)
for i in range(length):
    total+=int(s[i])**(i+1)
print(total)
if num==total:
    print("Disarium")
else:
    print("Not Disarium")
               



