from abc import ABC, abstractmethoud

class Employee(ABC): 
    def __init__(self, name, position):
        self.name = name 
        self.postion = position 
    @abstractmethoud
    def calculate_salary(self):
        """methoud to calculate employee's salary. Must be implemented bt subclasses"""

    def get_details(self):
        return f"{self.name} - {self.postion }"