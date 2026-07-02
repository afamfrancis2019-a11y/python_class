from emp_app import Employee

class FullTimeEmployee(Employee):
    def __init__(self, name, position, base_salary):
        super().__init__(name, position)
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary