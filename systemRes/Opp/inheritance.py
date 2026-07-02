class Parent : ### Super Class , Bas Class , Parent Class 
    def __init__(self , name , age , email):
        self.name = name 
        self.age = age 
        self.email= email


class Child(Parent): ### Sub Class , Derived Class , Child Class 
    def __init__(self, name, age , email , sch_name , grade):
     super().__init__(name, age, email)
     self.sch = sch_name
     self.gr = grade

    def get_details(self):
        return f"{self.name} {self.age} {self.email} {self.gr} {self.sch}"
    
    class Employee(Child):
        def __init__(self, name, age, email, sch_name, dept, salary):
            super().__init__()

        pass



    