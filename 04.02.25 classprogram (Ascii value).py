'''
#converting character from upper to lower case without using method
character=input()
if 'A'<=character<='Z':
    c=ord(character)+32
    converted=chr(c)
print(c)    
print(converted)

#converting character from upper to lower case using method
def check():
    character=input()
    if 'A'<=character<='Z':
        c=ord(character)+32
        converted=chr(c)
    print(c)    
    print(converted)
check()

#converting string from upper to lower case without using function
string=input("Enter a string : ")
for i in string:
    if 'A'<=i<='Z':
        c=ord(i)+32
        convert=chr(c)
    print(convert,end="")
        
#converting string from upper to lower case using function
def check():
    string=input("Enter a string : ")
    for i in string:
        if 'A'<=i<='Z':
            c=ord(i)+32
            convert=chr(c)
        print(convert,end="")    
check()

#converting string from lower to upper case without using function
string=input("Enter a string : ")
for i in string:
    if 'a'<=i<='z':
        c=ord(i)-32
        convert=chr(c)
    print(convert,end="")
        
#converting string from lower to upper case using method
def check():
    string=input("Enter a string : ")
    for i in string:
        if 'a'<=i<='z':
            c=ord(i)-32
            convert=chr(c)
        print(convert,end="")    
check()

# if the string is in upper case convert to lower case else converting to upper case using method
def check_lower(string):    
    c=ord(i)+32
    convert=chr(c)
    print(convert,end="")  
def check_upper(string):   
    c=ord(i)-32
    convert=chr(c)
    print(convert,end="")
string=input("Enter a string 1: ")
for i in string:
    if 'A'<=i<='Z':
        check_lower(i)
    else:
        check_upper(i)
'''
lst=input("Enter the string : ").split()
print(lst)
l=" "
for i in lst:
    for j in i:
        if  'A'<=i<='Z':
            c=ord(j)-32
            upper+=chr(c)
        l.append(upper)
    print("Upper case : ",l)
        



























        
