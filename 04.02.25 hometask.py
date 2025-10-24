#Question 1

def length_of_last_word(s):
    words=s.strip().split()
    last=words[-1]
    length=len(last)
    print("Output : ",length)
    print("The last word is ",last,"and the length is ",length)
s=input("Enter a String : ")
length_of_last_word(s)

#Question 2

def add_binary(a,b):
    x=int(a,2)
    y=int(b,2)
    add=x+y
    binary=bin(add)[2:]
    print("Output : ",binary)
x=input("a : ")
y=input("b : ")
add_binary(x,y)
    

