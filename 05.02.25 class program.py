###reverse a string without using in-built function
##
###without using def function
##string=input("Enter the string : ").strip()#rakshana    
##length=0
##reverse=" "
##for i in string:
##    length+=1
##for i in range(length-1,-1,-1):
##    reverse+=string[i]#reverse=a|an|ana|anah|anahs|anahsk|anahska|anahskar
##print("The reversed string is ",reverse)   
##
###using def function without passing parameter
##def reverse_string():
##    length=0
##    reverse=" "
##    for i in string:
##        length+=1
##    for i in range(length-1,-1,-1):
##        reverse+=string[i]#reverse=a|an|ana|anah|anahs|anahsk|anahska|anahskar
##    print("The reversed string is ",reverse) 
##string=input("Enter the string : ").strip()#rakshana    
##reverse_string()
##
###passing parameter in the function   
##def reverse_string(string):
##    length=0
##    reverse=" "
##    for i in string:
##        length+=1
##    for i in range(length-1,-1,-1):
##        reverse+=string[i]#reverse=a|an|ana|anah|anahs|anahsk|anahska|anahskar
##    return reverse
##string=input("Enter the string : ").strip()#rakshana    
##rev=reverse_string(string)
##print("The reversed string is ",rev)

#replace the letter in the given string

#without using def function
##
##string=input("Enter the string : ").strip()#rakshana
##to_replace=input("Enter a character to replace : ")#r
##replace_with=input("Enter a character to replace with : ")#R
##replaced_string=" "
##for c in string:
##    if c==to_replace:
##        replaced_string+=replace_with
##    else:
##        replaced_string+=c
##print("Replaced string is ",replaced_string)        
##    
###using def function without passing parameter
##def replace_char(): 
##    replaced_string=" "
##    for c in string:
##        if c==to_replace:
##            replaced_string+=replace_with
##        else:
##            replaced_string+=c
##    print("Replaced string is ",replaced_string)
##string=input("Enter the string : ").strip()#rakshana
##to_replace=input("Enter a character to replace : ")#r
##replace_with=input("Enter a character to replace with : ")#R
##replace_char()

###passing parameter in the function
##def replace_char(string):
##    replaced_string=" "
##    for c in string:
##        if c==to_replace:
##            replaced_string+=replace_with
##        else:
##            replaced_string+=c
##    return replaced_string
##
##string=input("Enter the string : ").strip()#rakshana
##to_replace=input("Enter a character to replace : ")#r
##replace_with=input("Enter a character to replace with : ")#R
##char=replace_char(string)
##print("Replaced string is ",char)

# sum of all prime numbers

num=int(input("Enter the number : "))
sum_primes=0
for num in range(2,num+1):
    for i in range(2,num):
        if num%i==0:
            break    
    else: 
        sum_primes+=num
        
print(sum_primes)        
    
















