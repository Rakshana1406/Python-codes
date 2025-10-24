#1

Students={"Anu":85, "Leena":78,"Meena":92,"Nethra":89}

ascending=dict(sorted(Students.items(),key=lambda k: k[1])) 
print("Ascending Marks: ",ascending)

descending=dict(sorted(Students.items(),key=lambda k: k[1],reverse=True)) 
print("Descending Marks: ",descending)

top_3=dict(sorted(Students.items(),key=lambda k: k[1],reverse=True)[:3]) 
print("Top Three Students: ",top_3)

sorted_name=dict(sorted(Students.items(),key=lambda k: k[0])) 
print("Sorted By Name: ",sorted_name) 
print()

#2 

Players=[("David",40),("Neymar",25),("Whelan",20),("Flamini",35)]

ascending_goals=sorted(Players,key=lambda k: k[1]) 
print("Ascending Goals: ",ascending_goals)

decending_goals=sorted(Players,key=lambda k: k[1],reverse=True) 
print("Decending Goals: ",decending_goals)

top_3_scorers=sorted(Players,key=lambda k: k[1],reverse=True)[:3] 
print("Top Three Scorers: ",top_3_scorers)

sorted_by_name=sorted(Players,key=lambda k: k[0]) 
print("Sorted By Name: ",sorted_by_name) 
print() 

#3

employees = {"Kanish": 4800,"Varshan": 5200,"Appu": 6000,"Sachin": 5500,"Sarvesh": 4500,}

high_earners=dict(filter(lambda x: x[1]>5000,employees.items())) 
print("Employees earning more than $5000:", high_earners) 
