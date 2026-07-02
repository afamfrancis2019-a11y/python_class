# This is a simple class that demonstrates encapsulation in Python
class Employee:
    def __init__(self, name, salary , email):
        ### Private attributes
        self._name= name
        ### private attributes 
        self._email = email 
        ## public attributes 
        self.salary = salary 
    ### Getter methoud for name attribute
    @property
    def name(self):
        return self._name 
    ### setter methoud for name attribute 
    @name.setter
    def name(self , name):
        if name !='':
            self._name= name 
        else:
            print('name cannot be empty')
            