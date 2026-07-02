from emp_app import Employee


class ContractEmployee(Employee):
    def __init__(self, name, position, hourly_rate, hours_worked):
        super().__init__(name, position)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked