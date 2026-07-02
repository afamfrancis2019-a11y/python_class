from emp_app import Employee 
from pt_emp import ContractEmployee
from ft_emp import FullTimeEmployee

def show_employee_info(employee: Employee):
    print(employee.get_details())
    print(f"salary: ${employee.calculate_salary():.2f}")

e1 = FullTimeEmployee("Alice", "Manager", 60000)
e2 = ContractEmployee("Bob", "Developer", 50, 120)

show_employee_info(e1)
show_employee_info(e2)
