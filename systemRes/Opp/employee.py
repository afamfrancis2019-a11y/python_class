
### Creating a class 
class Employee:
    def __init__(self , name , age , gender , salary , dob):
        ### instance variable 
        self.name = name 
        self.age = age 
        self.gender = gender 
        self.salary = salary 
        self.dob = dob 
        
        def __str__(self):
            return f'Name ::{self.name} , Age :::{self.age} , gender:::{self.gender}'
        
        def emp_details(self):
            return f'Name ::{self.name} , salary :::{self.salary} , Date of birth :::{self.dob}'
        
### object Creation ###  instantiation
from datetime import date 
engr = Employee ('Paul' , 34 , 'Male , 23450000.98 , date(2000 , 3 , 7)')
doc = Employee()
teacher = Employee()