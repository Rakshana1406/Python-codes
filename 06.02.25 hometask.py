def long_palin(s):
    if not s:
        return " "
    long=" "
    length=len(s)
    for i in range(length):
        for j in range(i,length):
            sub=s[i:j+1]
            rev=sub[::-1]
            if sub==rev and len(sub)>len(long):
                long=sub
    return long
string=input("Enter a string : ")
result=long_palin(string)
print("Longest palindrome substring : ",result)
