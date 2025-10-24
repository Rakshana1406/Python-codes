# lambda arguments : expression
'''
# adding no using lambda

add=lambda a,b : a+b
print(add(1,2,))

#square each element in a list

L1=list(map(int,input().split()))
print(L1)
square=map(lambda x : x**2,L1)
print(list(square))

#filter even numbers in a list

L2=list(map(int,input().split()))
print(L2)
even=filter(lambda x : x%2==0, L2)
print(list(even))

#sorted number 
t=[(7,2),(6,3),(4,1)]
print(t)
t1=sorted(t,key=lambda x : x[0])
t2=sorted(t,key=lambda x : x[1])
print(t1)
print(t2)

name=["Muthu","Kanish","Varshan"]
salary=[20000,40000,10000]
ph_no=[9840978410,9486557630,8531894470]
s=zip(name,salary,ph_no)
sort=sorted(s,key=lambda k : k[1])
print(sort)

#subtracting no using lambda

sub=lambda s,t : s-t
print(sub(7,4))

#cube each element in a list

li=list(map(int,input().split()))
print(li)
cube=map(lambda c : c**3 , li)
print(list(cube))



