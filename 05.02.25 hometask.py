#Question 1

def common(string):
    prefix=string[0] #flower
    for i in string[1:]:
        while not i.startswith(prefix):
            prefix=prefix[:-1]
            if not prefix:
                return "There is no common prefix among the input strings"
    return f"The common prefix is prefix {prefix}"
string=input("Enter the strings : ").split() #flower flow flight
print(string)
com=common(string)
print(com)

#Question 2

s=input() #abc
t=input() #ahbgdc
length1=len(s) #3
length2=len(t) #6
index=0 #3
for i in t:
    if index<length1 and s[index]==i:
        index+=1
    if index==length1:
        print("True")
        break
else:
    print("False")

    
