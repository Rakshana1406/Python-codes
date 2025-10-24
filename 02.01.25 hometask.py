from abc import ABC,abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_pay(self):
        pass
   
class SalariedEmployee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def calculate_pay(self):
        return self.salary/12

class HourlyEmployee:
    def __init__(self,name,hoursworked,hourlyrate):
        self.name=name
        self.hoursworked=hoursworked
        self.hourlyrate=hourlyrate
    def calculate_pay(self):
        return self.hoursworked*self.hourlyrate
        
name1=input("Enter the name : ")
name2=input("Enter the name : ")
salary=int(input("Enter the Annual Salary : "))
hoursworked=int(input("Enter the Hours worked : "))
hourlyrate=int(input("Enter the Hourly rate : "))
emp1 = SalariedEmployee(name1,salary)   
emp2 = HourlyEmployee(name2,hoursworked,hourlyrate)      
 
print(f"Salaried Employee ({emp1.name}) Pay: ${emp1.calculate_pay():.2f}") 
print(f"Hourly Employee ({emp2.name}) Pay: $emp2.calculate_pay():.2f}")
