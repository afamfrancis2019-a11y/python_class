class Employee:
    def __init__(self , name , age , number , salary ): 
        self.name = name
        self.age = age
        self.number =  number
        self.salary = salary
        
    def __str__(self):
        return f'My name is :{self.name} , My age is {self.age} years old, My number is {self.number}, My salary is {self.salary}'

employee = Employee('Frank', 24 , 34554 , 34444544.87)
print(employee)    
employee2= Employee('Augustine' , 26 , 56565, 4556778.90)
print(employee2)  