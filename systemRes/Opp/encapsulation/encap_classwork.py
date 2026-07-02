class Employee:
    def __init__(self , name , age , gender , salary , dob):
        ### instance variable 
        self.name = name 
        self.age = age 
        self.gender = gender 
        self.salary = salary 
        self.dob = dob 

    @property
    def gender(self):
     return self._gender
    
    @gender.setter
    def gender(self, gender):
       if gender != '':
          self._gender = gender
       else:
          print('provide gender')
    
    @gender.deleter
    def gender(self):
       del self._gender
       

