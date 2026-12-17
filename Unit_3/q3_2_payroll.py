# Name: MUSKAN KUMARI | Roll No: RU-26-02344| Unit: 3 | Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name:<12} | Dept: {self.department:<10} | Salary: Rs.{self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav", "CSE", 50000, 10000, 5000, 3000),
    PartTimeEmployee("E102", "Priya", "Math", 800, 40),
    Intern("E103", "Rohan", "AI Lab", 15000, 0.90)
]

print("--- Monthly University Payroll Report ---")
total_expenditure = 0
for emp in employees:
    emp.display_info()
    total_expenditure += emp.calculate_salary()

print(f"\nTotal Monthly Payroll Expenditure: Rs.{total_expenditure:,.2f}")