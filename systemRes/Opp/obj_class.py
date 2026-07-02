### An object can be defined isan instanceof a class
### A class can be defined a blueprint for object creation

### Creating A class 
class Student:
    def __init__(self , name , age , state ):  ### Constructor
        ### Instance variables
        self.name = 'John'
        self.age = 23
        self.state = state 
    
### Magic or Dender method  
    def __str__(self):
        return f'My name is ::{self.name} , My age is {self.age} , State ::{self.state}'

    def get_details(self):
        return f'My name is ::{self.name} , My age is {self.age} , State ::{self.state}'
#### Creating object or instance  (Instantiaton)
student = Student('John', 23 , Abia)
print(student.get_details)    
student2 = Student('Peter' , 26, Lagos)
print(student2.get_details)  
student3 = Student('Ann' , 20, Anambra)
print(student3.get_details)  


#### create a class Employee 
### name ,age, phone number and salary
## create two object from the class 